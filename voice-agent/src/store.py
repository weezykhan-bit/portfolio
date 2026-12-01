"""Where call results and the do-not-call list are kept.

The agent always keeps local files under data/ (see agent.py). That is enough for
practice on one machine, but a cloud deployment's disk is wiped on every restart.

SheetStore is the durable copy: a Google Sheet, written by a service account that
has been given access to that one spreadsheet. `get_store()` returns one when
SHEET_ID and a service account key are configured, and None otherwise.
"""

from __future__ import annotations

import json
import logging
import os
import time
import urllib.parse
from collections.abc import Awaitable, Callable
from pathlib import Path
from typing import Any

logger = logging.getLogger("agent.store")

CALLS_TAB = os.getenv("SHEET_CALLS_TAB", "AI Calls")
DNC_TAB = os.getenv("SHEET_DNC_TAB", "Do Not Call")

CALL_COLUMNS = [
    ("Started", "started_at"),
    ("Ended", "ended_at"),
    ("Name", "lead_name"),
    ("Role", "lead_role"),
    ("Phone", "phone_number"),
    ("Outcome", "outcome"),
    ("Interest", "interest"),
    ("Shoot type", "shoot_type"),
    ("Dates", "dates"),
    ("Days", "days"),
    ("Crew size", "crew_size"),
    ("Needs", "needs"),
    ("Questions asked", "questions"),
    ("Next step", "next_step"),
    ("Callback time", "callback_time"),
    ("Do not call", "do_not_call"),
    ("Status", "status"),
]
CALL_HEADER = [title for title, _ in CALL_COLUMNS] + ["Transcript"]
DNC_HEADER = ["Phone", "Name", "Added"]

# Google Sheets rejects cells over 50,000 characters.
MAX_CELL = 45_000


def normalise_number(number: str) -> str:
    return "".join(ch for ch in (number or "") if ch.isdigit() or ch == "+")


def call_row(result: dict[str, Any], transcript: str) -> list[str]:
    """One spreadsheet row for a finished call."""
    row = []
    for _, key in CALL_COLUMNS:
        value = result.get(key, "")
        if isinstance(value, bool):
            value = "Yes" if value else "No"
        elif isinstance(value, list):
            value = ", ".join(str(v) for v in value)
        row.append(str(value))
    row.append(transcript[:MAX_CELL])
    return row


def _client_session():
    """An HTTPS session that verifies certificates against certifi's CA bundle.

    Python has no CA bundle of its own on macOS or in slim container images, so
    relying on the system default fails there with CERTIFICATE_VERIFY_FAILED.
    """
    import ssl

    import aiohttp
    import certifi

    context = ssl.create_default_context(cafile=certifi.where())
    return aiohttp.ClientSession(
        timeout=aiohttp.ClientTimeout(total=10),
        connector=aiohttp.TCPConnector(ssl=context),
    )


# A request function: (method, url, json_body_or_None, params_or_None) -> parsed JSON.
Requester = Callable[
    [str, str, "dict[str, Any] | None", "dict[str, str] | None"],
    Awaitable["dict[str, Any]"],
]


class SheetStore:
    """Call results and the do-not-call list in a Google Sheet."""

    API = "https://sheets.googleapis.com/v4/spreadsheets/"
    SCOPE = "https://www.googleapis.com/auth/spreadsheets"

    def __init__(
        self,
        sheet_id: str,
        service_account: dict[str, Any],
        requester: Requester | None = None,
    ) -> None:
        self.base = self.API + sheet_id
        self.account = service_account
        self._request = requester or self._http
        self._token = ""
        self._token_expiry = 0.0
        self._tabs_ready: set[str] = set()

    # -- auth and transport ---------------------------------------------------

    async def _access_token(self) -> str:
        if self._token and time.time() < self._token_expiry - 60:
            return self._token
        import jwt

        now = int(time.time())
        token_uri = self.account.get("token_uri", "https://oauth2.googleapis.com/token")
        assertion = jwt.encode(
            {
                "iss": self.account["client_email"],
                "scope": self.SCOPE,
                "aud": token_uri,
                "iat": now,
                "exp": now + 3600,
            },
            self.account["private_key"],
            algorithm="RS256",
        )
        grant = {
            "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
            "assertion": assertion,
        }
        async with (
            _client_session() as s,
            s.post(token_uri, data=grant) as r,
        ):
            body = await r.json()
            if r.status != 200:
                raise RuntimeError(
                    f"Google sign-in failed ({r.status}): {body.get('error')}"
                )
        self._token = body["access_token"]
        self._token_expiry = time.time() + int(body.get("expires_in", 3600))
        return self._token

    async def _http(
        self,
        method: str,
        url: str,
        body: dict[str, Any] | None,
        params: dict[str, str] | None,
    ) -> dict[str, Any]:
        token = await self._access_token()
        headers = {"Authorization": f"Bearer {token}"}
        async with (
            _client_session() as s,
            s.request(method, url, json=body, params=params, headers=headers) as r,
        ):
            data = await r.json()
            if r.status >= 400:
                message = (data.get("error") or {}).get("message", "")
                raise RuntimeError(
                    f"Google Sheets {method} failed ({r.status}): {message}"
                )
            return data

    def _range(self, tab: str, cells: str) -> str:
        return f"{self.base}/values/" + urllib.parse.quote(f"'{tab}'!{cells}", safe="")

    async def _ensure_tab(self, tab: str, header: list[str]) -> None:
        if tab in self._tabs_ready:
            return
        meta = await self._request(
            "GET", self.base, None, {"fields": "sheets.properties.title"}
        )
        titles = {s["properties"]["title"] for s in meta.get("sheets", [])}
        if tab not in titles:
            await self._request(
                "POST",
                f"{self.base}:batchUpdate",
                {
                    "requests": [
                        {
                            "addSheet": {
                                "properties": {
                                    "title": tab,
                                    "gridProperties": {"frozenRowCount": 1},
                                }
                            }
                        }
                    ]
                },
                None,
            )
            await self._request(
                "PUT",
                self._range(tab, "A1"),
                {"values": [header]},
                {"valueInputOption": "RAW"},
            )
        self._tabs_ready.add(tab)

    async def _append(self, tab: str, header: list[str], row: list[str]) -> None:
        await self._ensure_tab(tab, header)
        # RAW stores text exactly as given, so nothing a lead says becomes a formula.
        await self._request(
            "POST",
            self._range(tab, "A1") + ":append",
            {"values": [row]},
            {"valueInputOption": "RAW", "insertDataOption": "INSERT_ROWS"},
        )

    # -- the store interface ----------------------------------------------------

    async def is_do_not_call(self, number: str) -> bool:
        """True if the number is on the list. Raises if the sheet can't be read:
        the caller must treat that as "don't dial", not as "not on the list"."""
        target = normalise_number(number)
        if not target:
            return False
        return await self._listed_in_sheet(target)

    async def add_do_not_call(self, number: str, name: str = "") -> None:
        target = normalise_number(number)
        if not target:
            return
        if await self._listed_in_sheet(target):
            return
        added = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
        await self._append(DNC_TAB, DNC_HEADER, [target, name, added])

    async def _listed_in_sheet(self, target: str) -> bool:
        await self._ensure_tab(DNC_TAB, DNC_HEADER)
        data = await self._request("GET", self._range(DNC_TAB, "A2:A"), None, None)
        return target in {normalise_number(r[0]) for r in data.get("values", []) if r}

    async def save_call(self, result: dict[str, Any], transcript: str) -> None:
        await self._append(CALLS_TAB, CALL_HEADER, call_row(result, transcript))

    async def rows(self, tab: str, last_column: str = "AZ") -> list[dict[str, str]]:
        """Every data row of a tab as a dict keyed by its header. Read-only.

        Each dict also has "_row": the row's number in the sheet (the header is 1).
        Returns [] for a tab that doesn't exist.
        """
        try:
            data = await self._request(
                "GET", self._range(tab, f"A1:{last_column}"), None, None
            )
        except RuntimeError as e:
            if "Unable to parse range" in str(e):
                return []
            raise
        values = data.get("values", [])
        if not values:
            return []
        header = [h.strip() for h in values[0]]
        out = []
        for number, row in enumerate(values[1:], start=2):
            if not any(cell.strip() for cell in row):
                continue
            record = {h: (row[i] if i < len(row) else "") for i, h in enumerate(header)}
            record["_row"] = str(number)
            out.append(record)
        return out


def load_service_account() -> dict[str, Any] | None:
    """The service account key, from GOOGLE_SERVICE_ACCOUNT_JSON (the key's contents)
    or GOOGLE_SERVICE_ACCOUNT_FILE (a path to it)."""
    raw = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON", "").strip()
    path = os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE", "").strip()
    if not raw and path and Path(path).exists():
        raw = Path(path).read_text()
    if not raw:
        return None
    account = json.loads(raw)
    if not account.get("client_email") or not account.get("private_key"):
        raise ValueError("service account key is missing client_email or private_key")
    return account


def get_store() -> SheetStore | None:
    sheet_id = os.getenv("SHEET_ID", "").strip()
    account = load_service_account()
    if sheet_id and account:
        return SheetStore(sheet_id, account)
    return None
