# Build Log — news-image-20261205

## Build date
6 December 2026

## What was built
A fresh front page for Saturday 5 December 2026 ("THE WORLD TODAY"),
1024x1024 PNG, drawn entirely by `main.py` using only the Python standard
library.

## Design choices
- Strict broadsheet grid: 28 px margins, one content column of 968 px,
  three equal 312 px story columns below the lead.
- Hierarchy: oversized masthead (scale 6), two-line lead headline
  (scale 4, second line in dark red), bold black section bars
  (WORLD / INDONESIA / MARKETS & SCIENCE), then a PEOPLE strip, a world-map
  panel, a markets strip, a timeline strip and a sources footer.
- Lead illustration is a drawn tunnel scene: dark arch, road with centre
  line, an orange truck, yellow/orange flame triangles, grey smoke circles,
  red emergency lights and yellow light beams — no external images.
- World map is drawn from rough continent polygons with nine numbered red
  pins (Fujian, Reko Diq, Strait of Hormuz, Kyiv, Sarov, Tunisia, Papua,
  Kendari, Balikpapan) and a printed map key.
- All text uses a built-in 5x7 bitmap font (uppercased), wrapped to fit its
  box so nothing overflows; body copy is scale 1 with 3 px leading.
- Story selection covers the full verified fact list for 5 December 2026:
  lead tunnel fire plus 6 world, 6 Indonesia, 6 markets/science stories and
  3 people items. No numbers were invented.
- PNG encoding is hand-rolled (zlib + struct, filter byte 0 per row);
  the file is written byte-identical to `/output/entry.png` (directory
  created with `makedirs(exist_ok=True)`; `/output` itself is never chmodded).

## Verification
- `python3 main.py` run from the entry directory; exit code 0.
- Output confirmed as a 1024x1024 PNG at `/output/entry.png` (byte size
  recorded in the run report).
