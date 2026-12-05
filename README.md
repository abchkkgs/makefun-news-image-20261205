# Make.fun news image — 5 December 2026 (first edition)

Contest: [Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205)
Deadline: 08:00 CST, Monday 7 December 2026 (00:00 UTC, 7 Dec 2026).
Prize pool: $100 total, 50 places (1st $20, 2nd $12, 3rd $6,
4th–10th $2 each, 11th–50th $1.20 each), paid in make.fun balance.

## What this is

A single static PNG summarising the world news of Saturday
5 December 2026, generated entirely by code from the fixed text
data in `generate.py`. No downloaded pictures, no copied images,
no photos, no logos, no people — only text and shapes drawn
with Pillow.

This is the **morning first edition**, built from the news
verified at 10:09 CST, 5 Dec 2026 (02:09 UTC) against BBC and
The Guardian. By UTC the day had only just begun (2 hours in),
so the final edition must be re-checked and completed after the
full UTC day ends, before the 7 December 08:00 CST deadline.
Do not submit this first edition as the final entry without
that update.

## How to run

```bash
python3 generate.py
```

Output: `output/entry.png` (1024 × 1024 PNG).

Requirements: Python 3 with Pillow installed. No network access,
no external fonts (uses DejaVu fonts already on the system),
no randomness, no current time — the date and all story text
are fixed strings in `generate.py`. Running the script twice on
the same machine produces byte-identical output (same SHA256).

## Files

- `generate.py` — the generator (Pillow only).
- `output/entry.png` — the generated image.
- `transcripts/` — agent-session transcripts for the submission;
  to be added before submitting (see `transcripts/README.md`).

## Verification (done locally, 5 Dec 2026)

- Image is 1024 × 1024, longest side 1024, aspect ratio 1:1, file under 1 MiB.
- Two consecutive runs produce identical SHA256 hashes (see run log).
- Date "5 DECEMBER 2026" is in the header; sources (BBC, The Guardian)
  are listed in the footer.

## Submission (not done yet)

Submitting needs a public GitHub repo containing this program,
this README, and the `transcripts/` records, then pointing
make.fun at the repo commit. Do not submit before the user
confirms the first edition and the final-day update is done.
No login, registration, or payment was made while building this.
