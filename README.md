# Claim-in-72-Hours (starter)

Voice-first crop-loss claims for PMFBY farmers. A voice agent will guide a farmer through reporting
a loss and taking the right photos inside the 72-hour window. This repo holds the part that makes
the evidence complete and consistent. The software never decides a payout.

## Run it (Python 3.10 or newer, nothing to install)

    python -m unittest -v
    python -m claim72.demo --scenario inundation      # also: wild_animal, late

## What is here
- `data/perils.json`: the seven loss types, the photos to ask for, the thresholds
- `claim72/engine.py`: the 72-hour clock, photo checks (time, GPS, duplicates), completeness, flags
- `claim72/pack.py`: builds a folder (photos, JSON, summary, SHA-256 manifest) and verifies it later
- `claim72/demo.py`: scripted run, no keys needed
- `prompts/farmer_agent.md`: system instruction for the voice agent
- `scripts/live_smoke_test.py`: checks that your Gemini API key can open a live voice session

## What is verified and what is proposed
Checked against official sources (Nov 2026): the loss types, the 72-hour intimation window, the
wild-animal add-on (states notify species and areas), paddy inundation returning from Kharif 2026,
and the localised-inundation exclusion for jute, mesta and sugarcane (as of the Feb 2026 Lok Sabha
reply). Everything else is a proposed default: the photo lists, the thresholds and the 14-day
post-harvest window. Have an insurer or loss assessor check them before you present them as the
scheme's rules.

## Ground rules
- The software prepares evidence. It never approves, rejects or prices a claim. A test guards this.
- Use demo data only. Do not store real farmers' voices, photos or locations without consent.
- Keep `pack_sha256` (in `manifest.json`) somewhere separate from the pack. Otherwise someone could
  edit a photo and the manifest together and the change would go unnoticed.
