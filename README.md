# Make.fun news image — 5 December 2026 (final edition)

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

This is the **final edition**, built from the full UTC day of
5 Dec 2026, verified 08:30 CST, 6 Dec 2026 (00:30 UTC) against
BBC and The Guardian. It replaces the morning first edition
(verified 10:09 CST, 5 Dec 2026, when the UTC day was only
2 hours old). Do not submit the first edition: it contained
two errors that the final edition corrects — Bolton was jailed
for six months (not given probation), and the F-16 was a US Air
Force jet (not from USS Abraham Lincoln). The final edition also
adds the Pakistan mine attack, the China tunnel fire and the
MI6 chief's warning, updates the Fort Hood execution as carried
out, and corrects the Papua death toll to 64.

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
- `transcripts/` — agent-session transcripts for the submission
  (see `transcripts/README.md`).

## Verification (done locally, 6 Dec 2026)

- Image is 1024 × 1024, longest side 1024, aspect ratio 1:1, file
  129,190 bytes (under 1 MiB).
- Two consecutive runs produce identical SHA256 hashes:
  `69c82400dec4cc1fe4540766937d7d927fb4729c865809295149aa37baed189a`.
- Date "5 DECEMBER 2026" is in the header; sources (BBC, The Guardian)
  are listed in the footer; the image was visually checked — all
  eight headlines and summaries fit, nothing is cut off.

## Submission (not done yet)

Submitting needs a public GitHub repo containing this program,
this README, and the `transcripts/` records, then pointing
make.fun at the repo commit. The user must confirm the final
edition first, and submitting to make.fun needs the user to be
logged in there. Only one submission per person for this bounty.
No login, registration, or payment was made while building this.
The generated PNG is uploaded to the repo alongside the code
(the GitHub connector only handles text files, so the PNG goes
up through the GitHub web upload).
