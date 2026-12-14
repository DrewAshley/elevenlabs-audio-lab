# ElevenLabs Audio Lab
Independent portfolio experiment — no relationship with ElevenLabs implied.

A small, reproducible text-to-speech experiment for human-edited narration. It uses the documented direct TTS API, not a cloned voice pipeline. Dry run is the default; live tests require an authorized voice, API key, and explicit rights confirmation, and may incur charges.
 
## Quick start (Python 3.10+, standard library)
```bash
python generate.py --voice-id demo
python -m unittest -v
```
For an intentional live experiment, set the ELEVENLABS_API_KEY environment variable locally using your preferred shell's secret-handling method, then run:
```bash
python generate.py --voice-id YOUR_AUTHORIZED_VOICE_ID --live --confirm-rights --output take-a.mp3
```
Never commit credentials, client manuscripts or recordings. Use the original included fictional passage or your own authorized text. Only use voices you are permitted to use; do not clone anyone without documented, specific consent. Provider retention settings and billing must be reviewed before sending confidential material.

## Experiment design
Generate two takes with the same authorized voice and passage; optionally vary only model (if supported). Log date, model, format, voice permission confirmation and take ID. Normalize listening volume outside the experiment; use the voice-assessment rubric and QC toolkit separately. Do not infer quality from loudness alone. Record pronunciation, missing words, emotional phrasing, artifacts and necessary human repairs. Retain raw take separately from edited master. Repeat with a licensed multilingual passage and qualified native reviewer before claiming multilingual quality.

## Evidence status
Request construction, dry run, rights gate and mocked response tested offline. No actual audio generated in the offline tests; the mock bytes are not a playable MP3. Live API compatibility, output quality and billing are not yet verified.
Reference: [ElevenLabs create speech API](https://elevenlabs.io/docs/api-reference/text-to-speech/convert).
