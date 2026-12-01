"""A local dashboard for running the Swastik Bhoomi calls.

    uv run python src/dashboard.py        # then open http://127.0.0.1:8787

It reads the leads, call results and do-not-call list from the Google Sheet and
places calls through src/dial.py. It runs on your own machine only: it listens on
127.0.0.1, and every action needs a token that is only in the page it serves, so
another website open in your browser can't place calls through it.

Needs SHEET_ID and GOOGLE_SERVICE_ACCOUNT_FILE (or _JSON). Calls also need the
LiveKit credentials in .env.local and TWILIO_FROM_NUMBER.
"""

from __future__ import annotations

import json
import logging
import os
import secrets
from datetime import datetime
from pathlib import Path

from aiohttp import web
from dotenv import load_dotenv

load_dotenv(".env.local")

from agent import (  # noqa: E402
    IST,
    add_to_do_not_call,
    within_calling_hours,
)
from dial import line_problem, start_call  # noqa: E402
from leads import find_callable, load_board  # noqa: E402
from store import get_store  # noqa: E402

logger = logging.getLogger("dashboard")
PAGE = Path(__file__).with_name("dashboard.html")
TOKEN = secrets.token_urlsafe(24)
HOST = "127.0.0.1"
PORT = int(os.getenv("DASHBOARD_PORT", "8787"))


STORE = web.AppKey("store", object)


def json_response(data: dict, status: int = 200) -> web.Response:
    return web.json_response(
        data, status=status, dumps=lambda d: json.dumps(d, ensure_ascii=False)
    )


def authorised(request: web.Request) -> bool:
    """Only the page this server handed out may trigger actions."""
    if not secrets.compare_digest(request.headers.get("X-Dashboard-Token", ""), TOKEN):
        return False
    origin = request.headers.get("Origin")
    return origin in (None, f"http://{HOST}:{PORT}", f"http://localhost:{PORT}")


def line_status() -> dict:
    now = datetime.now(IST)
    problem = line_problem()
    in_hours = within_calling_hours(now)
    start = os.getenv("CALL_HOURS_START", "10")
    end = os.getenv("CALL_HOURS_END", "19")
    return {
        "ready": problem is None and in_hours,
        "problem": problem
        or ("" if in_hours else f"Outside calling hours ({start}:00 to {end}:00 IST)"),
        "from_number": os.getenv("TWILIO_FROM_NUMBER", ""),
        "time": f"{now:%H:%M} IST",
    }


async def index(request: web.Request) -> web.Response:
    html = PAGE.read_text().replace("__TOKEN__", TOKEN)
    return web.Response(text=html, content_type="text/html")


async def data(request: web.Request) -> web.Response:
    store = request.app[STORE]
    if store is None:
        return json_response(
            {
                "error": "No Google Sheet configured (SHEET_ID and a service account key)."
            },
            503,
        )
    try:
        board = await load_board(store)
    except Exception as e:
        logger.exception("could not read the sheet")
        return json_response({"error": f"Could not read the sheet: {e}"}, 502)
    board["line"] = line_status()
    return json_response(board)


async def call(request: web.Request) -> web.Response:
    if not authorised(request):
        return json_response({"error": "Not authorised."}, 403)
    store = request.app[STORE]
    key = (await request.json()).get("key", "")
    # The browser sends only a key. The number comes from the sheet, and only from
    # the group the dashboard is allowed to call.
    board = await load_board(store)
    lead = find_callable(board, key)
    if lead is None:
        return json_response({"error": "That person is not in the callable list."}, 404)
    if not lead["valid_phone"]:
        return json_response({"error": "No usable phone number for this person."}, 400)
    started, message = await start_call(
        lead["phone"], lead["name"], lead["role"], store=store
    )
    logger.info("call %s -> %s", key, message)
    return json_response(
        {"started": started, "message": message}, 200 if started else 409
    )


async def opt_out(request: web.Request) -> web.Response:
    if not authorised(request):
        return json_response({"error": "Not authorised."}, 403)
    store = request.app[STORE]
    key = (await request.json()).get("key", "")
    lead = find_callable(await load_board(store), key)
    if lead is None or not lead["valid_phone"]:
        return json_response({"error": "Unknown person or no phone number."}, 404)
    add_to_do_not_call(lead["phone"])
    await store.add_do_not_call(lead["phone"], lead["name"])
    return json_response({"message": f"{lead['name']} added to Do Not Call."})


def make_app(store=None) -> web.Application:
    app = web.Application()
    app[STORE] = store if store is not None else get_store()
    app.add_routes(
        [
            web.get("/", index),
            web.get("/api/data", data),
            web.post("/api/call", call),
            web.post("/api/do-not-call", opt_out),
        ]
    )
    return app


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
    print(f"Dashboard: http://{HOST}:{PORT}   (Ctrl+C to stop)")
    web.run_app(make_app(), host=HOST, port=PORT, print=None)
