"""Swastik Bhoomi outbound sales caller (Hinglish), on LiveKit Agents.

Two ways to run it:
- Practice: `uv run python src/agent.py console`. You play the lead through the
  microphone. Set LEAD_NAME / LEAD_ROLE in .env.local to change who it thinks it's
  calling.
- Phone: run `uv run python src/agent.py dev` (or deploy), then dispatch the agent
  with metadata {"phone_number": "+91...", "name": "...", "role": "..."}. The agent
  dials through SIP_OUTBOUND_TRUNK_ID and greets the lead once they pick up.

Code, not the model, owns the call record: the model reports what the lead said
through `save_lead_details` and `end_call`, and the code writes the result file,
keeps the do-not-call list and refuses to dial numbers that are on it or outside
calling hours.
"""

import asyncio
import json
import logging
import os
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Literal
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
from livekit import api
from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    JobContext,
    RunContext,
    STTContextOptions,
    TurnHandlingOptions,
    cli,
    function_tool,
    get_job_context,
    inference,
    room_io,
)
from livekit.plugins import ai_coustics

from script import instructions, opening_line
from store import SheetStore, get_store

logger = logging.getLogger("agent")

load_dotenv(".env.local")

DATA_DIR = Path(os.getenv("CALL_DATA_DIR", "data"))
CALLS_DIR = DATA_DIR / "calls"
DNC_FILE = DATA_DIR / "do_not_call.txt"
IST = ZoneInfo("Asia/Kolkata")

Outcome = Literal[
    "Interested",
    "Future prospect",
    "Not interested",
    "Call back later",
    "Wrong number",
    "Do not call",
    "No conversation",
]
Interest = Literal["Hot", "Warm", "Cold", "Unknown"]


@dataclass
class CallRecord:
    """The one authoritative record of this call. Only code writes it."""

    lead_name: str
    lead_role: str
    phone_number: str
    started_at: str
    shoot_type: str = ""
    dates: str = ""
    days: str = ""
    crew_size: str = ""
    needs: str = ""
    questions: list[str] = field(default_factory=list)
    outcome: str = ""
    interest: str = ""
    next_step: str = ""
    callback_time: str = ""
    do_not_call: bool = False
    status: str = "in progress"
    ended_at: str = ""


def normalise_number(number: str) -> str:
    return "".join(ch for ch in number if ch.isdigit() or ch == "+")


def on_do_not_call_list(number: str) -> bool:
    if not number or not DNC_FILE.exists():
        return False
    target = normalise_number(number)
    return any(
        normalise_number(line) == target
        for line in DNC_FILE.read_text().splitlines()
        if line.strip()
    )


def add_to_do_not_call(number: str) -> None:
    if not number or on_do_not_call_list(number):
        return
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with DNC_FILE.open("a") as f:
        f.write(normalise_number(number) + "\n")


def within_calling_hours(now: datetime) -> bool:
    start = int(os.getenv("CALL_HOURS_START", "10"))
    end = int(os.getenv("CALL_HOURS_END", "19"))
    return start <= now.hour < end


class SalesCaller(Agent):
    def __init__(self, record: CallRecord, store: SheetStore | None = None) -> None:
        self.record = record
        self.store = store
        super().__init__(
            instructions=instructions(
                caller_name=os.getenv("CALLER_NAME", "Rajesh"),
                caller_gender=os.getenv("CALLER_GENDER", "male"),
                lead_name=record.lead_name,
                lead_role=record.lead_role,
            ),
        )

    @function_tool
    async def save_lead_details(
        self,
        context: RunContext,
        shoot_type: str = "",
        dates: str = "",
        days: str = "",
        crew_size: str = "",
        needs: str = "",
        question_asked: str = "",
    ) -> str:
        """Record a detail the lead just told you, in English, using only what they actually said.

        Call this whenever the lead mentions their shoot type, dates, number of shoot days,
        crew size or needs (floors / outdoor / crew stay), or asks about something such as
        pricing or availability. Pass only the fields they just mentioned; leave the rest
        empty. Empty fields keep their earlier value, so never pass a field just to clear it.

        Args:
            shoot_type: Kind of shoot only: film, web series, ad, music video or other.
            dates: When the shoot is, as they said it.
            days: How many shoot days, as they said it.
            crew_size: How many people, as they said it.
            needs: Floors, outdoor locations, crew stay or other, as they said it.
            question_asked: A topic they asked about, e.g. "pricing" or "availability".
        """
        updates = {
            "shoot_type": shoot_type,
            "dates": dates,
            "days": days,
            "crew_size": crew_size,
            "needs": needs,
        }
        changed = {k: v.strip() for k, v in updates.items() if v and v.strip()}
        for key, value in changed.items():
            setattr(self.record, key, value)
        question = (question_asked or "").strip()
        if question and question not in self.record.questions:
            self.record.questions.append(question)
        logger.info("lead details updated: %s", changed or "(no new fields)")
        checkpoint(self.record, context.session if context else None)
        still_unknown = [
            k
            for k in ("shoot_type", "dates", "days", "crew_size", "needs")
            if not getattr(self.record, k)
        ]
        return json.dumps({"saved": changed, "still_unknown": still_unknown})

    @function_tool
    async def record_do_not_call(self, context: RunContext) -> str:
        """Put this lead on the do-not-call list.

        Call this immediately, before you reply, as soon as the lead asks not to be
        called again (e.g. "don't call me", "dobara call mat karna", "number delete karo").
        Then apologise, confirm they won't be called again, say goodbye and call end_call.
        """
        self.record.do_not_call = True
        add_to_do_not_call(self.record.phone_number)
        checkpoint(self.record, context.session if context else None)
        await sheet_opt_out(self.store, self.record)
        logger.info("lead added to do-not-call list")
        return "Added to the do-not-call list."

    @function_tool
    async def end_call(
        self,
        context: RunContext,
        outcome: Outcome,
        interest: Interest,
        next_step: str,
        callback_time: str = "",
        do_not_call: bool = False,
    ) -> None:
        """End the call after you have said goodbye, and record how it went.

        Call this only after your goodbye line. Use it when the lead is clearly not interested,
        asked not to be called, is busy (after confirming a callback time), or once the next
        step is confirmed.

        Args:
            outcome: Interested = has a shoot coming and wants details, a quote, a recce or a
                callback. Future prospect = no shoot now but open later or happy to get details.
                Call back later = busy, asked to talk another time. Do not call = asked not to be
                called. No conversation = the lead never really spoke.
            interest: Hot = shoot within about 2 months and wants a quote or recce. Warm = has a
                project and wants details. Cold = no project. Unknown if you can't tell.
            next_step: What happens next, e.g. "Send quote + stage chart on WhatsApp", "Recce",
                "Team to call back". Empty string if nothing.
            callback_time: When to call back, as the lead said it, if they asked for a callback.
            do_not_call: True only if the lead asked not to be called again.
        """
        self.record.outcome = outcome
        self.record.interest = interest
        self.record.next_step = next_step
        self.record.callback_time = callback_time
        # An opt-out recorded earlier in the call is never undone here.
        self.record.do_not_call = (
            self.record.do_not_call or do_not_call or outcome == "Do not call"
        )
        if self.record.do_not_call:
            add_to_do_not_call(self.record.phone_number)
            await sheet_opt_out(self.store, self.record)

        await context.wait_for_playout()
        await finish_call(self.record, context.session, self.store)


def record_path(record: CallRecord) -> Path:
    """One file per call, named after when it started."""
    stamp = record.started_at[:19].replace("-", "").replace(":", "").replace("T", "-")
    return CALLS_DIR / f"{stamp or 'unknown'}.json"


def checkpoint(record: CallRecord, session: AgentSession | None) -> None:
    """Write the record as it stands now.

    Called at the start of the call and after every change, so a call that ends
    abruptly (lead hangs up, line drops, process killed) still leaves what was said
    on disk. A call that never reaches end_call stays marked "in progress".
    """
    CALLS_DIR.mkdir(parents=True, exist_ok=True)
    transcript = session.history.to_dict() if session is not None else {}
    record_path(record).write_text(
        json.dumps(
            {"result": asdict(record), "transcript": transcript},
            ensure_ascii=False,
            indent=2,
        )
    )


def finalise(record: CallRecord, session: AgentSession | None) -> bool:
    """Mark the call ended and write it locally. True only the first time."""
    if record.status == "ended":
        return False
    record.outcome = record.outcome or "No conversation"
    record.status = "ended"
    record.ended_at = datetime.now(IST).isoformat(timespec="seconds")
    checkpoint(record, session)
    logger.info("call saved to %s: %s", record_path(record), record.outcome)
    return True


def transcript_text(session: AgentSession | None) -> str:
    """The conversation as plain "Agent: ..." / "Lead: ..." lines."""
    if session is None:
        return ""
    lines = []
    for item in session.history.items:
        if getattr(item, "type", "") != "message":
            continue
        speaker = {"assistant": "Agent", "user": "Lead"}.get(item.role)
        text = (item.text_content or "").strip()
        if speaker and text:
            lines.append(f"{speaker}: {text}")
    return "\n".join(lines)


SHEET_TIMEOUT = 12  # seconds; a slow sheet must never hang a call


async def sheet_opt_out(store: SheetStore | None, record: CallRecord) -> bool:
    """Copy an opt-out to the sheet. The local list already has it either way."""
    if store is None or not record.phone_number:
        return False
    try:
        await asyncio.wait_for(
            store.add_do_not_call(record.phone_number, record.lead_name),
            SHEET_TIMEOUT,
        )
        return True
    except Exception:
        logger.exception("could not write the opt-out to the sheet; kept locally")
        return False


async def publish(
    record: CallRecord, session: AgentSession | None, store: SheetStore | None
) -> None:
    """End the call's record: write it locally, then to the sheet. Runs once."""
    if not finalise(record, session) or store is None:
        return
    try:
        await asyncio.wait_for(
            store.save_call(asdict(record), transcript_text(session)), SHEET_TIMEOUT
        )
        logger.info("call written to the sheet")
    except Exception:
        logger.exception(
            "could not write the call to the sheet; it is still in %s",
            record_path(record),
        )


async def finish_call(
    record: CallRecord, session: AgentSession, store: SheetStore | None = None
) -> None:
    """Save the call, then hang up."""
    await publish(record, session, store)
    ctx = get_job_context()
    if ctx is not None:
        try:
            await ctx.delete_room()
        except Exception:  # console mode has no real room to delete
            logger.debug("delete_room failed", exc_info=True)
    session.shutdown()


ANSWER_TIMEOUT = 75  # seconds to wait for the lead to pick up


def lead_identity(phone_number: str) -> str:
    return f"lead-{normalise_number(phone_number)}"


async def dial_refusal(phone_number: str, store: SheetStore | None) -> str | None:
    """Why this number must not be dialled right now, or None if it may be.

    Every route that places a call runs this first.
    """
    now = datetime.now(IST)
    if on_do_not_call_list(phone_number):
        return "number is on the do-not-call list"
    if not within_calling_hours(now):
        return f"outside calling hours ({now:%H:%M} IST)"
    if store is not None:
        # If the sheet can't be read we don't know who has opted out: don't dial.
        try:
            if await asyncio.wait_for(
                store.is_do_not_call(phone_number), SHEET_TIMEOUT
            ):
                return "number is on the do-not-call sheet"
        except Exception:
            logger.exception("do-not-call sheet check failed")
            return "could not check the do-not-call sheet"
    return None


server = AgentServer()


@server.rtc_session(agent_name=os.getenv("AGENT_NAME", "swastik-caller"))
async def sales_call(ctx: JobContext):
    dial = json.loads(ctx.job.metadata or "{}")
    phone_number = (dial.get("phone_number") or "").strip()
    record = CallRecord(
        lead_name=dial.get("name") or os.getenv("LEAD_NAME", ""),
        lead_role=dial.get("role") or os.getenv("LEAD_ROLE", ""),
        phone_number=phone_number,
        started_at=datetime.now(IST).isoformat(timespec="seconds"),
    )
    ctx.log_context_fields = {"room": ctx.room.name}

    store = get_store()
    if store is None:
        logger.warning(
            "no Google Sheet configured: call records and the do-not-call list "
            "stay on this machine's disk only"
        )

    await ctx.connect()

    participant_identity = None
    if phone_number and dial.get("via") == "twilio":
        # dial.py already ran the do-not-call and calling-hours checks and asked
        # Twilio to ring the lead. They only appear in the room once they answer.
        participant_identity = dial.get("participant_identity") or lead_identity(
            phone_number
        )
        try:
            await asyncio.wait_for(
                ctx.wait_for_participant(identity=participant_identity),
                ANSWER_TIMEOUT,
            )
        except asyncio.TimeoutError:
            logger.info("call to %s was not answered", phone_number)
            await publish(record, None, store)
            ctx.shutdown()
            return
    elif phone_number:
        trunk_id = os.getenv("SIP_OUTBOUND_TRUNK_ID", "")
        refusal = (
            "SIP_OUTBOUND_TRUNK_ID is not set"
            if not trunk_id
            else await dial_refusal(phone_number, store)
        )
        if refusal:
            logger.warning("not dialling %s: %s", phone_number, refusal)
            ctx.shutdown()
            return

        participant_identity = lead_identity(phone_number)
        try:
            await ctx.api.sip.create_sip_participant(
                api.CreateSIPParticipantRequest(
                    room_name=ctx.room.name,
                    sip_trunk_id=trunk_id,
                    sip_call_to=phone_number,
                    participant_identity=participant_identity,
                    wait_until_answered=True,
                )
            )
        except api.SipCallError as e:
            logger.warning(
                "call to %s failed: %s %s",
                phone_number,
                e.sip_status_code,
                e.sip_status,
            )
            ctx.shutdown()
            return
        await ctx.wait_for_participant(identity=participant_identity)

    session = AgentSession(
        # Deepgram Flux Multilingual understands Hindi and English in the same call.
        stt=inference.STT(model="deepgram/flux-general-multi", language="multi"),
        stt_context_options=STTContextOptions(
            keyterms=[
                "Swastik Bhoomi",
                "Umargam",
                "recce",
                "web series",
                "stage chart",
            ],
            keyterm_detection={"enabled": True},
        ),
        llm=inference.LLM(model=os.getenv("LLM_MODEL", "google/gemma-4-31b-it")),
        # Cartesia Sonic 3.6 speaks Hindi. Set AGENT_VOICE to a Cartesia voice ID to pick
        # the voice; without it the provider's default voice is used.
        tts=inference.TTS(
            model=os.getenv("TTS_MODEL", "cartesia/sonic-3.6"),
            language="hi",
            **(
                {"voice": os.environ["AGENT_VOICE"]} if os.getenv("AGENT_VOICE") else {}
            ),
        ),
        turn_handling=TurnHandlingOptions(
            turn_detection=inference.TurnDetector(),
            preemptive_generation={"enabled": True},
        ),
    )

    # If the call ends any other way than end_call (the lead hangs up, the line drops,
    # or the process is stopped), still keep what was said. The shutdown callback runs
    # however the job ends; the close event alone does not fire on every exit path.
    pending: set[asyncio.Task] = set()

    @session.on("close")
    def _on_close(_ev) -> None:
        task = asyncio.create_task(publish(record, session, store))
        pending.add(task)
        task.add_done_callback(pending.discard)

    async def _on_shutdown(_reason: str = "") -> None:
        await publish(record, session, store)
        if pending:
            await asyncio.gather(*pending, return_exceptions=True)

    # Transcript lines are added as they're spoken; keep the file current with them.
    @session.on("conversation_item_added")
    def _on_item(_ev) -> None:
        if record.status != "ended":
            checkpoint(record, session)

    ctx.add_shutdown_callback(_on_shutdown)

    await session.start(
        agent=SalesCaller(record, store),
        room=ctx.room,
        room_options=room_io.RoomOptions(
            participant_identity=participant_identity,
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=ai_coustics.audio_enhancement(
                    model=ai_coustics.EnhancerModel.QUAIL_VF_S
                ),
            ),
        ),
    )

    # A warm hello only, spoken verbatim; the introduction follows the lead's answer.
    await session.say(opening_line(record.lead_name))


if __name__ == "__main__":
    cli.run_app(server)
