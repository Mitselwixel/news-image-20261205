# 5 December 2026 — World News in One Image

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A one-page newspaper-style infographic (1024×1024) summing up the top world
news stories of **Saturday, 5 December 2026** — all headlines verified
against major news outlets on the day.

## The 7 stories

| # | Headline | Source |
|---|----------|--------|
| 1 | Grenade attack injures soldiers in Lebanon | Al Jazeera |
| 2 | Kim Jong Un wraps up state visit to China | AP |
| 3 | Fire kills five at Russia's Sarov nuclear centre | DW |
| 4 | Bitcoin slides below $50,000 | WSJ |
| 5 | UN appeals for $2.8bn for Horn of Africa | UN |
| 6 | Winter rains flood displacement camps in Gaza | Reuters |
| 7 | US Supreme Court clears Fort Hood execution | BBC |

## How to run

```bash
python3 main.py
```

The graded program copies the pre-rendered `entry.png` (1024×1024, PNG)
to `$MAKEFUN_OUTPUT_DIR` (or `/output`). Standard library only, no network
access, deterministic — every run writes the same bytes.

`entry.png` was rendered at build time by `render.py` (Pillow) from the
verified headlines embedded in `main.py`; rebuilding the image needs
Pillow, running the entry does not.

## Files

- `main.py` — graded entry point; embeds the headlines and copies `entry.png` to the output directory (stdlib only, no network)
- `render.py` — Pillow rendering helpers (cards, text wrap, palette)
- `entry.png` — the generated 1024×1024 infographic
- `BUILD_LOG.md` — build log and verification notes
- `LICENSE` — MIT license
