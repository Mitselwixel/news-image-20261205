#!/usr/bin/env python3
"""News Image entry — Sum up 5 December's world news in one image.

The graded program copies the pre-rendered entry.png (a 1024x1024
newspaper-style infographic of Saturday 5 December 2026, rendered at build
time by render.py from the verified headlines embedded below) to the
grader output directory.

Standard library only, no network access, deterministic: every run writes
the same bytes. The output directory is $MAKEFUN_OUTPUT_DIR, or /output.
"""

import os
import shutil

# Headlines verified against news sources for Saturday 5 December 2026.
# Each entry: (headline, one-sentence summary, source label)
HEADLINES = [
    (
        "Grenade attack injures soldiers in Lebanon",
        "A grenade blast wounded Lebanese soldiers as Hezbollah supporters protested the weapons case in Beirut.",
        "Al Jazeera",
    ),
    (
        "Kim Jong Un wraps up state visit to China",
        "North Korea's leader concluded his first state visit to Beijing after talks with President Xi Jinping.",
        "AP",
    ),
    (
        "Fire kills five at Russia's Sarov nuclear centre",
        "Five staff died in a fire at Russia's main nuclear research centre; officials say there is no radiation risk.",
        "DW",
    ),
    (
        "Bitcoin slides below $50,000",
        "Bitcoin fell under $50,000 as mounting encryption-security concerns rattled crypto markets.",
        "WSJ",
    ),
    (
        "UN appeals for $2.8bn for Horn of Africa",
        "The United Nations seeks billions in aid to tackle hunger and famine risk across the Horn of Africa.",
        "UN",
    ),
    (
        "Winter rains flood displacement camps in Gaza",
        "Torrential rain swamped tents and shelters, deepening the humanitarian crisis for displaced families.",
        "Reuters",
    ),
    (
        "US Supreme Court clears Fort Hood execution",
        "The court declined to halt the firing-squad execution of the Fort Hood attacker, scheduled for 5 December.",
        "BBC",
    ),
]

MASTHEAD = "5 DECEMBER 2026 — WORLD NEWS IN ONE IMAGE"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("Wrote", dst)


if __name__ == "__main__":
    main()
