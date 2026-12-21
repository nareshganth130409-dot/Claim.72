"""Smoke test: can your API key open a Gemini Live session and get a spoken reply?

Setup (once):
    pip install google-genai
    macOS/Linux:  export GEMINI_API_KEY="your-key"
    Windows PS :  $env:GEMINI_API_KEY="your-key"

Run from the project root:
    python scripts/live_smoke_test.py

It prints the transcript of the agent's reply. It does not play audio.
Status: written from the Live API docs but NOT yet run end to end.
"""
import asyncio
import os
import pathlib

from google import genai

MODEL = os.environ.get("LIVE_MODEL", "gemini-3.8-live")
PROMPT = pathlib.Path(__file__).resolve().parent.parent / "prompts" / "farmer_agent.md"


async def main() -> None:
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    config = {
        "response_modalities": ["AUDIO"],
        "system_instruction": PROMPT.read_text(encoding="utf-8"),
        "output_audio_transcription": {},
    }
    async with client.aio.live.connect(model=MODEL, config=config) as session:
        await session.send_realtime_input(text="Hello. My paddy field was flooded last night.")
        async for response in session.receive():
            content = response.server_content
            if content and content.output_transcription and content.output_transcription.text:
                print(content.output_transcription.text, end="", flush=True)
            if content and content.turn_complete:
                break
    print()


if __name__ == "__main__":
    asyncio.run(main())
