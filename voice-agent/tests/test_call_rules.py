"""Rules the code enforces, independent of what the model says.

These run without LiveKit credentials: `uv run pytest`.
"""

import json
from datetime import datetime

import pytest

import agent
from agent import CallRecord, SalesCaller
from script import opening_line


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
        "started_at": "",
    }
    base.update(kw)
    return CallRecord(**base)


# --- do-not-call list --------------------------------------------------------


def test_number_added_to_do_not_call_is_refused_in_any_format():
    agent.add_to_do_not_call("+91 98765 43210")
    assert agent.on_do_not_call_list("+919876543210")
    assert agent.on_do_not_call_list("+91-98765-43210")


def test_other_numbers_are_not_blocked_by_someone_elses_opt_out():
    agent.add_to_do_not_call("+91 98765 43210")
    assert not agent.on_do_not_call_list("+91 98765 43211")


def test_do_not_call_list_has_no_duplicates():
    agent.add_to_do_not_call("+91 98765 43210")
    agent.add_to_do_not_call("+919876543210")
    assert agent.DNC_FILE.read_text().splitlines() == ["+919876543210"]


def test_empty_number_is_never_added():
    agent.add_to_do_not_call("")
    assert not agent.DNC_FILE.exists()


# --- calling hours -----------------------------------------------------------


@pytest.mark.parametrize(
    ("hour", "allowed"),
    [(9, False), (10, True), (14, True), (18, True), (19, False), (22, False)],
)
def test_calling_hours_default_to_10_to_19_ist(hour, allowed, monkeypatch):
    monkeypatch.delenv("CALL_HOURS_START", raising=False)
    monkeypatch.delenv("CALL_HOURS_END", raising=False)
    assert (
        agent.within_calling_hours(datetime(2026, 12, 1, hour, 30, tzinfo=agent.IST))
        is allowed
    )


# --- save_lead_details: omission preserves --------------------------------


async def test_saving_one_detail_keeps_the_others():
    caller = SalesCaller(make_record())
    await caller.save_lead_details(None, shoot_type="web series", crew_size="120")
    result = json.loads(await caller.save_lead_details(None, dates="next month"))

    assert caller.record.shoot_type == "web series"
    assert caller.record.crew_size == "120"
    assert caller.record.dates == "next month"
    assert result["saved"] == {"dates": "next month"}
    assert result["still_unknown"] == ["days", "needs"]


async def test_blank_values_never_clear_a_saved_detail():
    caller = SalesCaller(make_record())
    await caller.save_lead_details(None, days="2")
    await caller.save_lead_details(None, days="   ")
    assert caller.record.days == "2"


async def test_a_correction_replaces_only_that_field():
    caller = SalesCaller(make_record())
    await caller.save_lead_details(None, days="2", crew_size="120")
    await caller.save_lead_details(None, days="3")
    assert (caller.record.days, caller.record.crew_size) == ("3", "120")


async def test_null_fields_from_the_model_are_ignored():
    caller = SalesCaller(make_record())
    await caller.save_lead_details(None, days="2")
    await caller.save_lead_details(None, days=None, question_asked=None)
    assert caller.record.days == "2"
    assert caller.record.questions == []


async def test_questions_are_collected_without_repeats():
    caller = SalesCaller(make_record())
    await caller.save_lead_details(None, question_asked="pricing")
    await caller.save_lead_details(None, question_asked="availability")
    await caller.save_lead_details(None, question_asked="pricing")
    assert caller.record.questions == ["pricing", "availability"]


# --- opening line ------------------------------------------------------------


def test_opening_uses_first_name_only():
    assert opening_line("Rohit Sharma") == "Hi Rohit जी, कैसे हैं आप?"


def test_opening_without_a_usable_name_stays_generic():
    assert opening_line("") == "Hi, नमस्ते जी... कैसे हैं आप?"
    assert opening_line("Shree Ganesh Films Pvt Ltd") == "Hi, नमस्ते जी... कैसे हैं आप?"


# --- records survive an abrupt end -------------------------------------------


async def test_details_are_on_disk_before_the_call_ends():
    caller = SalesCaller(make_record(started_at="2026-12-01T19:08:49+05:30"))
    await caller.save_lead_details(None, shoot_type="ad film", dates="January")

    saved = json.loads(agent.record_path(caller.record).read_text())["result"]
    assert saved["shoot_type"] == "ad film"
    assert saved["dates"] == "January"
    assert saved["status"] == "in progress"
    assert saved["ended_at"] == ""


def test_finalise_marks_ended_once_and_keeps_one_file():
    record = make_record(started_at="2026-12-01T19:08:49+05:30")
    agent.finalise(record, None)
    first_end = record.ended_at
    agent.finalise(record, None)

    assert record.status == "ended"
    assert record.outcome == "No conversation"
    assert record.ended_at == first_end
    assert len(list(agent.CALLS_DIR.iterdir())) == 1


# --- opting out --------------------------------------------------------------


async def test_opt_out_is_recorded_immediately():
    caller = SalesCaller(make_record(started_at="2026-12-01T19:08:49+05:30"))
    await caller.record_do_not_call(None)

    assert agent.on_do_not_call_list("+91 98765 43210")
    saved = json.loads(agent.record_path(caller.record).read_text())["result"]
    assert saved["do_not_call"] is True


# --- caller gender -----------------------------------------------------------


def test_male_caller_uses_masculine_hindi():
    from script import instructions

    text = instructions("Rajesh", "Rohit Sharma", "Producer", "male")
    assert "मैं Rajesh बोल रहा हूँ" in text
    assert "समझ गया" in text
    assert "बोल रही" not in text and "समझ गई" not in text


def test_female_caller_uses_feminine_hindi():
    from script import instructions

    text = instructions("Priya", "Rohit Sharma", "Producer", "female")
    assert "मैं Priya बोल रही हूँ" in text
    assert "समझ गई" in text
    assert "बोल रहा हूँ" not in text
