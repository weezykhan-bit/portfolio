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
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import shutil
import subprocess
import sys
import time

from dotenv import load_dotenv
from livekit import api

load_dotenv(".env.local")

from agent import dial_refusal, lead_identity, normalise_number  # noqa: E402
from store import get_store  # noqa: E402


def twilio_cli() -> str:
    path = os.getenv("TWILIO_CLI") or shutil.which("twilio")
    if not path:
        raise SystemExit("Twilio CLI not found. Set TWILIO_CLI to its full path.")
    return path


async def place_call(number: str, name: str, role: str, country: str) -> int:
    number = normalise_number(number)
    if not number.startswith("+"):
        raise SystemExit("Give the number in international form, e.g. +919930989222")
    from_number = os.getenv("TWILIO_FROM_NUMBER", "").strip()
    if not from_number:
        raise SystemExit(
            "TWILIO_FROM_NUMBER is not set (a number on your Twilio account)"
        )

    refusal = await dial_refusal(number, get_store())
    if refusal:
        print(f"Not dialling {number}: {refusal}")
        return 2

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
    finally:
        await lkapi.aclose()

    # Twilio fetches the call's instructions from the https form of the stream URL.
    twiml_url = session.connect_url.replace("wss://", "https://", 1)
    result = subprocess.run(
        [
            twilio_cli(),
            "api:core:calls:create",
            "--from",
            from_number,
            "--to",
            number,
            "--url",
            twiml_url,
            "--properties",
            "sid,status",
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"Twilio refused the call: {(result.stderr or result.stdout).strip()}")
        return 1
    print(result.stdout.strip())
    print(f"Ringing {number}. LiveKit room: {room}")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("number", help="number to call, e.g. +919930989222")
    parser.add_argument("--name", default="", help="lead's name, for the greeting")
    parser.add_argument("--role", default="", help="lead's role, e.g. Producer")
    parser.add_argument("--country", default="IN", help="destination country code")
    args = parser.parse_args()
    sys.exit(asyncio.run(place_call(args.number, args.name, args.role, args.country)))


if __name__ == "__main__":
    main()
