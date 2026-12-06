#!/usr/bin/env python3
"""Generate the make.fun news-image entry for 5 December 2026.

Deterministic, offline, no external dependencies beyond Pillow.
Only code and the fixed text data below are used to draw the image:
no downloaded pictures, no copied images, no network access,
no randomness, no current time. Running this script twice on the
same machine produces byte-identical output.

Usage: python3 generate.py
Output: output/entry.png (1024 x 1024 PNG)
"""

import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------------------
# Fixed data — FINAL EDITION, verified 08:30 CST, 6 Dec 2026 (00:30 UTC)
# against BBC and The Guardian, covering the full UTC day of 5 Dec 2026.
# Changes vs the 10:09 CST morning edition (8 stories):
#  - CORRECTED Bolton: he was jailed for 6 months + $2.25m fine, NOT given
#    18 months' probation / $30,000 fine / 500 hours (that was what his
#    lawyers had asked for). BBC, WSJ, CNN, USA Today all confirm prison.
#  - CORRECTED F-16: a US Air Force jet, NOT from USS Abraham Lincoln
#    (F-16s do not fly from carriers). Pilot rescued by a drone boat;
#    a US official believes a missile hit it, cause still under
#    investigation. Iran's friendly-fire claim is unconfirmed.
#  - CORRECTED Papua toll: 62 dead across Papua (39 in Wamena) + 2 in
#    Kendari = 64 total, not "62 in Wamena".
#  - UPDATED Fort Hood: the execution was CARRIED OUT on 5 Dec — first US
#    military execution since 1961 — not merely "set to go ahead".
#  - ADDED (after 02:09 UTC): Pakistan mine attack, China tunnel fire,
#    MI6 chief's Russia/AI warning.
#  - DROPPED as stale for 5 Dec: Spain election (voted 29 Nov; talks only),
#    Huang chip-curbs warning (said 1 Dec; the 5 Dec news was the
#    transcript, less significant than the stories above), Texas hunger
#    strike (figures disputed by ICE; only 3 detainees sheriff-confirmed).
# No figures invented. No unconfirmed claims (e.g. Kyiv casualties,
# Bitcoin moves, Iran friendly-fire claim) are included as fact.
# ---------------------------------------------------------------------------

DATE_LINE = "SATURDAY  •  5 DECEMBER 2026"
TITLE = "WORLD NEWS"
SUBHEAD = "Eight top stories — verified against BBC and The Guardian"
FOOTER_SOURCES = "Sources: BBC  •  The Guardian"
FOOTER_NOTE = "Verified 08:30 CST, 6 Dec 2026 (00:30 UTC)  •  Final edition"

STORIES = [
    (
        "US executes Fort Hood attacker by firing squad",
        "Nidal Hasan, convicted over the 2009 shooting that killed 13, was "
        "put to death on Saturday — the first US military execution since 1961.",
    ),
    (
        "Eight killed in attack on Pakistan mine",
        "Gunmen attacked Barrick's Reko Diq copper-gold project in "
        "Balochistan; three foreigners were among the dead and dozens were "
        "held hostage.",
    ),
    (
        "Tunnel fire in China kills 26",
        "A truck caught fire in an expressway tunnel in China, killing 26 "
        "people, state media reported.",
    ),
    (
        "F-16 downed near Strait of Hormuz; pilot rescued",
        "The US Air Force jet went down on Friday; its pilot was picked up "
        "by a drone boat. A US official believes a missile hit it; the cause "
        "is under investigation.",
    ),
    (
        "Bolton jailed for six months over classified files",
        "Trump's ex-adviser was sentenced to six months in prison and a "
        "$2.25m fine for retaining classified notes; he must surrender on "
        "8 February.",
    ),
    (
        "Blast at Russian nuclear centre kills five",
        "An accident at the Sarov weapons research facility killed five "
        "people; officials say there is no threat.",
    ),
    (
        "At least 64 killed in riots in Papua, Indonesia",
        "Unrest after Papua's independence anniversary left 62 dead across "
        "Papua, 39 of them in Wamena, and two more in Kendari; 69 were injured.",
    ),
    (
        "MI6 chief accuses Russia of sabotage and cyberattacks",
        "Britain's spy chief said Russia was behind sabotage, assassinations "
        "and cyberattacks, and warned of the 'catastrophic risks' of AI in "
        "warfare.",
    ),
]

# ---------------------------------------------------------------------------
# Layout — all sizes fixed, no randomness.
# ---------------------------------------------------------------------------

W, H = 1024, 1024
MARGIN = 48
HEADER_H = 122
NAVY = (20, 33, 61)
NAVY_LIGHT = (31, 48, 84)
GOLD = (201, 162, 39)
PAPER = (247, 245, 239)
INK = (24, 24, 24)
GREY = (90, 90, 90)
RULE = (180, 175, 160)
RED = (158, 34, 34)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_TITLE = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")
F_SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")


def load(size, path):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_width):
    """Greedy word wrap; deterministic."""
    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def main():
    title_font = load(52, F_TITLE)
    date_font = load(25, F_BOLD)
    subhead_font = load(18, F_SERIF)
    num_font = load(20, F_BOLD)
    head_font = load(22, F_BOLD)
    body_font = load(17, F_REG)
    foot_font = load(18, F_BOLD)
    note_font = load(15, F_REG)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Header band
    d.rectangle([0, 0, W, HEADER_H], fill=NAVY)
    d.rectangle([0, HEADER_H, W, HEADER_H + 4], fill=GOLD)
    d.text((MARGIN, 16), TITLE, font=title_font, fill=(255, 255, 255))
    d.text((MARGIN, 82), DATE_LINE, font=date_font, fill=(232, 196, 106))

    # Subhead
    y = HEADER_H + 18
    d.text((MARGIN, y), SUBHEAD, font=subhead_font, fill=GREY)

    # Stories — one column, eight fixed rows
    content_w = W - 2 * MARGIN
    text_x = MARGIN + 52
    text_w = content_w - 52
    row_top = HEADER_H + 58
    row_h = 93
    for i, (headline, summary) in enumerate(STORIES):
        top = row_top + i * row_h
        # Number badge
        cx, cy = MARGIN + 17, top + 18
        d.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=NAVY)
        num = str(i + 1)
        tw = d.textlength(num, font=num_font)
        d.text((cx - tw / 2, cy - 13), num, font=num_font, fill=(255, 255, 255))
        # Headline
        d.text((text_x, top), headline, font=head_font, fill=INK)
        # Summary, wrapped to at most 2 lines
        lines = wrap(d, summary, body_font, text_w)[:2]
        ly = top + 32
        for line in lines:
            d.text((text_x, ly), line, font=body_font, fill=(58, 58, 58))
            ly += 23
        # Divider between stories (not after the last)
        if i < len(STORIES) - 1:
            d.line(
                [(MARGIN, top + row_h - 10), (W - MARGIN, top + row_h - 10)],
                fill=RULE,
                width=1,
            )

    # Footer
    foot_top = row_top + len(STORIES) * row_h + 2
    d.line([(MARGIN, foot_top), (W - MARGIN, foot_top)], fill=NAVY, width=2)
    d.text((MARGIN, foot_top + 10), FOOTER_SOURCES, font=foot_font, fill=NAVY)
    d.text((MARGIN, foot_top + 38), FOOTER_NOTE, font=note_font, fill=GREY)

    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    img.save(out_path, format="PNG", optimize=True)

    with open(out_path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"Wrote {out_path}")
    print(f"Size: {W}x{H}, SHA256: {digest}")


if __name__ == "__main__":
    main()
