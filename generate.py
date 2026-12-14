"""Consent-based ElevenLabs TTS experiment; dry run by default."""
import argparse
import json
import os
from pathlib import Path
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

def build_request(voice_id, text, model, key):
    url = "https://api.elevenlabs.io/v1/text-to-speech/" + quote(voice_id, safe="") + "?" + urlencode({"output_format": "mp3_44100_128"})
    return Request(url, data=json.dumps({"text": text, "model_id": model}).encode(),
                   headers={"xi-api-key": key, "Content-Type":"application/json", "Accept":"audio/mpeg"},
                   method="POST")

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--voice-id", required=True)
    p.add_argument("--text", type=Path, default=Path(__file__).with_name("sample.txt"))
    p.add_argument("--model", default="eleven_multilingual_v2")
    p.add_argument("--output", type=Path, default=Path("sample.mp3"))
    p.add_argument("--live", action="store_true")
    p.add_argument("--confirm-rights", action="store_true", help="Confirm text/voice rights and consent")
    a = p.parse_args(argv)
    text = a.text.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 1000:
        p.error("experiment requires 1–1000 characters")
    if not a.live:
        print(json.dumps({"mode":"dry run", "characters": len(text), "model":a.model,
                          "format":"mp3_44100_128", "output":str(a.output)}, indent=2))
        return 0
    if not a.confirm_rights:
        p.error("live use requires --confirm-rights")
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        p.error("set ELEVENLABS_API_KEY in your environment")
    if a.output.exists():
        p.error("output exists; choose a new file")
    with urlopen(build_request(a.voice_id, text, a.model, key), timeout=60) as response:
        if not response.headers.get_content_type().startswith("audio/"):
            raise ValueError("Non-audio response")
        data = response.read(10_000_001)
    if not data or len(data) > 10_000_000:
        raise ValueError("Empty or oversized response")
    with a.output.open("xb") as f:
        f.write(data)
    print("Generated audio; listening review required.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
