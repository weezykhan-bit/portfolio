"""The dashboard's lead board and its call endpoint, against a fake sheet.

No network, no Google account, no phone line: `uv run pytest`.
"""

import urllib.parse

import pytest
from test_store import FakeSheets, make_store

import agent
import dashboard
from leads import india_e164, load_board
from store import CALL_HEADER, CALLS_TAB, DNC_HEADER, DNC_TAB

OUTREACH_HEADER = ["#", "Group", "Role", "Name", "Phone", "Status", "Replied on"]
ENQUIRY_HEADER = ["Ref", "Name", "Full number", "Stage", "Shoot type"]


class FakeBook(FakeSheets):
    """FakeSheets that also answers whole-tab reads (A1:AZ)."""

    async def __call__(self, method, url, body, params):
        path = urllib.parse.unquote(url)
        if method == "GET" and path.endswith("!A1:AZ"):
            tab = path.split("'")[1]
            if tab not in self.tabs:
                raise RuntimeError(
                    "Google Sheets GET failed (400): Unable to parse range"
                )
            return {"values": self.tabs[tab]}
        return await super().__call__(method, url, body, params)


def make_book() -> FakeBook:
    book = FakeBook()
    book.tabs["WhatsApp Outreach"] = [
        OUTREACH_HEADER,
        ["1", "Producers", "Producer", "Asha Rao", "98765 43210", "Replied", "30 Nov"],
        ["2", "Producers", "Producer", "Cold Contact", "98765 00001", "Not sent", ""],
        ["3", "Directors", "Director", "No Reply", "98765 00002", "Sent", ""],
        [
            "4",
            "Directors",
            "Director",
            "Opted Out",
            "+91 98765 00003",
            "Replied",
            "29 Nov",
        ],
    ]
    book.tabs["WhatsApp Leads"] = [
        ENQUIRY_HEADER,
        ["", "Vikram Shah", "+91 90000 11111", "Reviewing enquiry", "Ad film"],
    ]
    book.tabs[DNC_TAB] = [DNC_HEADER, ["+919876500003", "Opted Out", "x"]]
    row = [""] * len(CALL_HEADER)
    row[CALL_HEADER.index("Started")] = "2026-12-01T12:00:00+05:30"
    row[CALL_HEADER.index("Phone")] = "+919876543210"
    row[CALL_HEADER.index("Outcome")] = "Interested"
    book.tabs[CALLS_TAB] = [CALL_HEADER, row]
    return book


@pytest.fixture(autouse=True)
def isolated(tmp_path, monkeypatch):
    monkeypatch.setattr(agent, "DATA_DIR", tmp_path)
    monkeypatch.setattr(agent, "CALLS_DIR", tmp_path / "calls")
    monkeypatch.setattr(agent, "DNC_FILE", tmp_path / "do_not_call.txt")


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("98765 43210", "+919876543210"),
        ("09876543210", "+919876543210"),
        ("919876543210", "+919876543210"),
        ("+91 98765-43210", "+919876543210"),
        ("+1 507 706 5169", "+15077065169"),
        ("12345", ""),
        ("", ""),
    ],
)
def test_numbers_are_normalised_assuming_india(raw, expected):
    assert india_e164(raw) == expected


async def test_only_engaged_people_are_callable():
    board = await load_board(make_store(make_book()))
    names = {lead["name"] for lead in board["leads"]}

    assert names == {"Asha Rao", "Opted Out", "Vikram Shah"}
    assert "Cold Contact" not in names and "No Reply" not in names
    assert board["outreach_statuses"] == {"Replied": 2, "Not sent": 1, "Sent": 1}
    assert board["outreach_total"] == 4


async def test_board_marks_opt_outs_and_last_call():
    board = await load_board(make_store(make_book()))
    by_name = {lead["name"]: lead for lead in board["leads"]}

    assert by_name["Opted Out"]["do_not_call"] is True
    assert by_name["Asha Rao"]["do_not_call"] is False
    assert by_name["Asha Rao"]["last_outcome"] == "Interested"
    assert by_name["Vikram Shah"]["phone"] == "+919000011111"


async def call_api(aiohttp_client, monkeypatch, key, token=None, dialled=None):
    async def fake_start_call(number, name="", role="", country="IN", store=None):
        if dialled is not None:
            dialled.append(number)
        return True, f"Ringing {number}"

    monkeypatch.setattr(dashboard, "start_call", fake_start_call)
    client = await aiohttp_client(dashboard.make_app(make_store(make_book())))
    headers = {"X-Dashboard-Token": dashboard.TOKEN if token is None else token}
    return await client.post("/api/call", json={"key": key}, headers=headers)


async def test_call_uses_the_number_from_the_sheet(aiohttp_client, monkeypatch):
    dialled = []
    res = await call_api(aiohttp_client, monkeypatch, "outreach:2", dialled=dialled)
    assert res.status == 200
    assert dialled == ["+919876543210"]  # row 2 of the tab is Asha Rao


async def test_a_cold_contact_cannot_be_called_by_guessing_its_key(
    aiohttp_client, monkeypatch
):
    dialled = []
    res = await call_api(aiohttp_client, monkeypatch, "outreach:3", dialled=dialled)
    assert res.status == 404
    assert dialled == []


async def test_call_without_the_page_token_is_refused(aiohttp_client, monkeypatch):
    dialled = []
    res = await call_api(
        aiohttp_client, monkeypatch, "outreach:2", token="wrong", dialled=dialled
    )
    assert res.status == 403
    assert dialled == []
