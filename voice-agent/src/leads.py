"""Who appears on the dashboard, and who may be called from it.

The sheet has three kinds of people:

- engaged: Outreach contacts whose Status is "Replied", and enquiries in the
  "WhatsApp Leads" tab. They have been in touch with the studio. They get a Call
  button.
- not engaged: every other Outreach contact (not messaged yet, messaged with no
  reply, not on WhatsApp). They are counted and shown, never dialled. Automated
  sales calls to people who haven't engaged break TRAI's rules on commercial calls.
- opted out: anyone on the do-not-call list, whichever group they are in.

A contact moves into the callable group by itself when their Status becomes
"Replied" in the sheet.
"""

from __future__ import annotations

import os
from collections import Counter
from typing import Any

from store import CALLS_TAB, DNC_TAB, SheetStore, normalise_number

OUTREACH_TAB = os.getenv("SHEET_OUTREACH_TAB", "WhatsApp Outreach")
ENQUIRIES_TAB = os.getenv("SHEET_ENQUIRIES_TAB", "WhatsApp Leads")
CALLABLE_OUTREACH_STATUSES = {"replied"}


def india_e164(raw: str) -> str:
    """A phone number as +<country><number>, assuming India when no country is given.

    Returns "" for anything that can't be a full number.
    """
    digits = "".join(ch for ch in (raw or "") if ch.isdigit())
    has_plus = (raw or "").strip().startswith("+")
    if has_plus and 8 <= len(digits) <= 15:
        return "+" + digits
    digits = digits.lstrip("0")
    if len(digits) == 10:
        return "+91" + digits
    if len(digits) == 12 and digits.startswith("91"):
        return "+" + digits
    return ""


def _last_calls(call_rows: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    latest: dict[str, dict[str, str]] = {}
    for row in call_rows:
        phone = normalise_number(row.get("Phone", ""))
        if phone:
            latest[phone] = row  # rows are appended in time order
    return latest


async def load_board(store: SheetStore) -> dict[str, Any]:
    """Everything the dashboard shows, read fresh from the sheet."""
    outreach = await store.rows(OUTREACH_TAB)
    enquiries = await store.rows(ENQUIRIES_TAB)
    calls = await store.rows(CALLS_TAB)
    dnc_rows = await store.rows(DNC_TAB)

    opted_out = {normalise_number(r.get("Phone", "")) for r in dnc_rows} - {""}
    last_call = _last_calls(calls)

    def lead(key: str, name: str, role: str, raw_phone: str, source: str, detail: str):
        phone = india_e164(raw_phone)
        previous = last_call.get(phone, {})
        return {
            "key": key,
            "name": name.strip() or "(no name)",
            "role": role.strip(),
            "phone": phone,
            "source": source,
            "detail": detail.strip(),
            "do_not_call": phone in opted_out,
            "valid_phone": bool(phone),
            "last_outcome": previous.get("Outcome", ""),
            "last_called": previous.get("Started", ""),
        }

    callable_leads = []
    statuses: Counter[str] = Counter()
    for row in outreach:
        status = (row.get("Status") or "").strip() or "(blank)"
        statuses[status] += 1
        if status.lower() in CALLABLE_OUTREACH_STATUSES:
            replied = row.get("Replied on", "").strip()
            callable_leads.append(
                lead(
                    f"outreach:{row['_row']}",
                    row.get("Name", ""),
                    row.get("Role", "") or row.get("Group", ""),
                    row.get("Phone", ""),
                    "Replied on WhatsApp",
                    f"Replied {replied}" if replied else "",
                )
            )
    for row in enquiries:
        if not (row.get("Name") or row.get("Full number")):
            continue
        callable_leads.append(
            lead(
                f"enquiry:{row['_row']}",
                row.get("Name", ""),
                row.get("Shoot type", ""),
                row.get("Full number", ""),
                "WhatsApp enquiry",
                row.get("Stage", ""),
            )
        )

    recent = [
        {
            "started": r.get("Started", ""),
            "name": r.get("Name", ""),
            "phone": r.get("Phone", ""),
            "outcome": r.get("Outcome", ""),
            "interest": r.get("Interest", ""),
            "next_step": r.get("Next step", ""),
            "shoot": " · ".join(
                x for x in (r.get("Shoot type"), r.get("Dates"), r.get("Days")) if x
            ),
        }
        for r in reversed(calls[-25:])
    ]
    return {
        "leads": callable_leads,
        "outreach_statuses": dict(statuses.most_common()),
        "outreach_total": len(outreach),
        "recent_calls": recent,
        "do_not_call": [
            {
                "phone": r.get("Phone", ""),
                "name": r.get("Name", ""),
                "added": r.get("Added", ""),
            }
            for r in dnc_rows
        ],
    }


def find_callable(board: dict[str, Any], key: str) -> dict[str, Any] | None:
    """The lead with this key, only if the dashboard is allowed to call them."""
    for lead in board["leads"]:
        if lead["key"] == key:
            return lead
    return None
