"""Place one outbound call through Twilio (no SIP trunk needed).

    uv run python src/dial.py +919930989222 --name "Rohit Sharma" --role Producer

Run it from voice-agent/ on a machine where the Twilio CLI is logged in. It:

1. refuses if the number is on the do-not-call list or sheet, or it is outside
   calling hours (the same checks the agent runs for SIP calls);
2. asks LiveKit for a connector session, which also sends the deployed agent to
   the call's room;
3. asks Twilio to ring the number and bridge the answered call into that room.

Needs LIVEKIT_URL / LIVEKIT_API_KEY / LIVEKIT_API_SECRET (from .env.local) and
TWILIO_FROM_NUMBER, a phone number on your Twilio account. Set SHEET_ID and
GOOGLE_SERVICE_ACCOUNT_FILE to use the same do-not-call sheet as the agent.

The dashboard (src/dashboard.py) places calls through `start_call` too.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import shutil
import sys
import time

from dotenv import load_dotenv
from livekit import api

load_dotenv(".env.local")

from agent import dial_refusal, lead_identity, normalise_number  # noqa: E402
from store import SheetStore, get_store  # noqa: E402


def twilio_cli() -> str | None:
    return os.getenv("TWILIO_CLI") or shutil.which("twilio")


def line_problem() -> str | None:
    """Why no call can be placed at all right now, or None if a line is set up."""
    if not os.getenv("TWILIO_FROM_NUMBER", "").strip():
        return "no phone line is connected yet (TWILIO_FROM_NUMBER is not set)"
    if not twilio_cli():
        return "the Twilio command-line tool was not found (set TWILIO_CLI to its path)"
    return None


async def start_call(
    number: str,
    name: str = "",
    role: str = "",
    country: str = "IN",
    store: SheetStore | None = None,
) -> tuple[bool, str]:
    """Run the pre-dial checks, then ask Twilio to ring `number`.

    Returns (started, message). Never raises for an expected refusal.
    """
    number = normalise_number(number)
    if not number.startswith("+"):
        return False, "Number must be in international form, e.g. +919930989222"
    problem = line_problem()
    if problem:
        return False, problem

    refusal = await dial_refusal(number, store if store is not None else get_store())
    if refusal:
        return False, f"Not dialling: {refusal}"

    identity = lead_identity(number)
    room = f"call-{number.lstrip('+')}-{int(time.time())}"
    metadata = json.dumps(
        {
            "phone_number": number,
            "name": name,
            "role": role,
            "via": "twilio",
            "participant_identity": identity,
        }
    )
    lkapi = api.LiveKitAPI()
    try:
        session = await lkapi.connector.connect_twilio_call(
            api.ConnectTwilioCallRequest(
                twilio_call_direction=api.ConnectTwilioCallRequest.TWILIO_CALL_DIRECTION_OUTBOUND,
                room_name=room,
                destination_country=country,
                participant_identity=identity,
                participant_name=name or number,
                agents=[
                    api.RoomAgentDispatch(
                        agent_name=os.getenv("AGENT_NAME", "swastik-caller"),
                        metadata=metadata,
                    )
                ],
            )
        )
    except Exception as e:
        return False, f"LiveKit could not open the call: {e}"
    finally:
        await lkapi.aclose()

    # Twilio fetches the call's instructions from the https form of the stream URL.
    twiml_url = session.connect_url.replace("wss://", "https://", 1)
    proc = await asyncio.create_subprocess_exec(
        twilio_cli(),
        "api:core:calls:create",
        "--from",
        os.environ["TWILIO_FROM_NUMBER"].strip(),
        "--to",
        number,
        "--url",
        twiml_url,
        "--properties",
        "sid,status",
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    out, err = await proc.communicate()
    if proc.returncode != 0:
        detail = (err or out).decode(errors="replace").strip()
        return False, f"Twilio refused the call: {detail}"
    return True, f"Ringing {number} (room {room})"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("number", help="number to call, e.g. +919930989222")
    parser.add_argument("--name", default="", help="lead's name, for the greeting")
    parser.add_argument("--role", default="", help="lead's role, e.g. Producer")
    parser.add_argument("--country", default="IN", help="destination country code")
    args = parser.parse_args()
    started, message = asyncio.run(
        start_call(args.number, args.name, args.role, args.country)
    )
    print(message)
    sys.exit(0 if started else 1)


if __name__ == "__main__":
    main()
