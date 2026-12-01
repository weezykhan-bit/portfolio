"""The Google Sheet store, tested against a small in-memory fake of the Sheets API.

No network and no Google account: `uv run pytest`.
"""

import urllib.parse

import pytest

import agent
from agent import CallRecord, SalesCaller
from store import CALL_HEADER, CALLS_TAB, DNC_HEADER, DNC_TAB, SheetStore, call_row


class FakeSheets:
    """Just enough of the Sheets API: tab list, add tab, write header, append, read."""

    def __init__(self, fail: bool = False) -> None:
        self.tabs: dict[str, list[list[str]]] = {}
        self.fail = fail
        self.value_options: list[str] = []

    async def __call__(self, method, url, body, params):
        if self.fail:
            raise RuntimeError("Google Sheets is unreachable")
        if params and "valueInputOption" in params:
            self.value_options.append(params["valueInputOption"])
        path = urllib.parse.unquote(url.split("/spreadsheets/sheet123", 1)[1])
        if method == "GET" and path == "":
            return {"sheets": [{"properties": {"title": t}} for t in self.tabs]}
        if method == "POST" and path == ":batchUpdate":
            title = body["requests"][0]["addSheet"]["properties"]["title"]
            self.tabs[title] = []
            return {}
        tab = path.split("'")[1]
        if method == "PUT":
            self.tabs[tab] = [body["values"][0]]
            return {}
        if method == "POST" and path.endswith(":append"):
            self.tabs[tab].append(body["values"][0])
            return {}
        if method == "GET":
            return {"values": [[row[0]] for row in self.tabs[tab][1:]]}
        raise AssertionError(f"unexpected request {method} {path}")


def make_store(fake: FakeSheets) -> SheetStore:
    return SheetStore("sheet123", {"client_email": "x", "private_key": "x"}, fake)


@pytest.fixture(autouse=True)
def isolated_data_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(agent, "DATA_DIR", tmp_path)
    monkeypatch.setattr(agent, "CALLS_DIR", tmp_path / "calls")
    monkeypatch.setattr(agent, "DNC_FILE", tmp_path / "do_not_call.txt")


def make_record(**kw) -> CallRecord:
    base = {
        "lead_name": "Rohit Sharma",
        "lead_role": "Producer",
        "phone_number": "+91 98765 43210",
        "started_at": "2026-12-01T19:08:49+05:30",
    }
    base.update(kw)
    return CallRecord(**base)


# --- do-not-call list in the sheet -------------------------------------------


async def test_opt_out_creates_the_tab_and_is_found_in_any_format():
    fake = FakeSheets()
    store = make_store(fake)
    await store.add_do_not_call("+91 98765 43210", "Rohit Sharma")

    assert fake.tabs[DNC_TAB][0] == DNC_HEADER
    assert fake.tabs[DNC_TAB][1][:2] == ["+919876543210", "Rohit Sharma"]
    assert await store.is_do_not_call("+91-98765-43210")
    assert not await store.is_do_not_call("+91 98765 43211")


async def test_same_number_is_listed_once():
    fake = FakeSheets()
    store = make_store(fake)
    await store.add_do_not_call("+91 98765 43210")
    await store.add_do_not_call("+919876543210")
    assert len(fake.tabs[DNC_TAB]) == 2  # header + one number


async def test_a_number_added_by_hand_in_the_sheet_is_respected():
    fake = FakeSheets()
    fake.tabs[DNC_TAB] = [DNC_HEADER, ["+91 90000 00001", "", ""]]
    assert await make_store(fake).is_do_not_call("+919000000001")


async def test_unreachable_sheet_raises_instead_of_saying_not_listed():
    store = make_store(FakeSheets(fail=True))
    with pytest.raises(RuntimeError):
        await store.is_do_not_call("+91 98765 43210")


# --- call rows ---------------------------------------------------------------


def test_call_row_lines_up_with_the_header():
    result = {
        "started_at": "2026-12-01T19:08:49+05:30",
        "lead_name": "Rohit Sharma",
        "phone_number": "+919876543210",
        "outcome": "Interested",
        "questions": ["pricing", "availability"],
        "do_not_call": False,
    }
    row = dict(zip(CALL_HEADER, call_row(result, "Agent: Hi")))
    assert len(call_row(result, "")) == len(CALL_HEADER)
    assert row["Name"] == "Rohit Sharma"
    assert row["Questions asked"] == "pricing, availability"
    assert row["Do not call"] == "No"
    assert row["Transcript"] == "Agent: Hi"


def test_a_very_long_transcript_is_cut_to_fit_a_cell():
    assert len(call_row({}, "x" * 80_000)[-1]) <= 45_000


async def test_text_is_stored_raw_so_it_cannot_become_a_formula():
    fake = FakeSheets()
    store = make_store(fake)
    await store.save_call({"needs": '=IMPORTXML("http://evil","//a")'}, "")
    assert set(fake.value_options) == {"RAW"}
    assert fake.tabs[CALLS_TAB][1][CALL_HEADER.index("Needs")].startswith("=IMPORTXML")


# --- the agent using the store -----------------------------------------------


async def test_ended_call_is_written_to_the_sheet_once():
    fake = FakeSheets()
    store = make_store(fake)
    record = make_record(shoot_type="web series", outcome="Interested")

    await agent.publish(record, None, store)
    await agent.publish(record, None, store)

    rows = fake.tabs[CALLS_TAB]
    assert len(rows) == 2  # header + one call
    saved = dict(zip(CALL_HEADER, rows[1]))
    assert saved["Outcome"] == "Interested"
    assert saved["Shoot type"] == "web series"
    assert saved["Status"] == "ended"


async def test_opt_out_during_a_call_reaches_the_sheet_immediately():
    fake = FakeSheets()
    caller = SalesCaller(make_record(), make_store(fake))
    await caller.record_do_not_call(None)

    assert fake.tabs[DNC_TAB][1][0] == "+919876543210"
    assert agent.on_do_not_call_list("+91 98765 43210")


async def test_sheet_failure_keeps_the_call_and_opt_out_locally():
    store = make_store(FakeSheets(fail=True))
    caller = SalesCaller(make_record(), store)

    await caller.record_do_not_call(None)  # must not raise
    await agent.publish(caller.record, None, store)  # must not raise

    assert agent.on_do_not_call_list("+91 98765 43210")
    assert agent.record_path(caller.record).exists()
    assert caller.record.status == "ended"


# --- the checks every dialling route runs first ------------------------------


@pytest.fixture
def any_hour(monkeypatch):
    monkeypatch.setenv("CALL_HOURS_START", "0")
    monkeypatch.setenv("CALL_HOURS_END", "24")


async def test_a_clean_number_in_hours_may_be_dialled(any_hour):
    assert await agent.dial_refusal("+91 98765 43210", make_store(FakeSheets())) is None


async def test_number_on_the_local_list_is_refused(any_hour):
    agent.add_to_do_not_call("+91 98765 43210")
    reason = await agent.dial_refusal("+919876543210", None)
    assert reason == "number is on the do-not-call list"


async def test_number_on_the_sheet_is_refused(any_hour):
    fake = FakeSheets()
    fake.tabs[DNC_TAB] = [DNC_HEADER, ["+91 98765 43210", "", ""]]
    reason = await agent.dial_refusal("+919876543210", make_store(fake))
    assert reason == "number is on the do-not-call sheet"


async def test_unreachable_sheet_means_do_not_dial(any_hour):
    reason = await agent.dial_refusal(
        "+91 98765 43210", make_store(FakeSheets(fail=True))
    )
    assert reason == "could not check the do-not-call sheet"


async def test_outside_calling_hours_is_refused(monkeypatch):
    monkeypatch.setenv("CALL_HOURS_START", "0")
    monkeypatch.setenv("CALL_HOURS_END", "0")
    reason = await agent.dial_refusal("+91 98765 43210", None)
    assert reason.startswith("outside calling hours")
