# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Mitselwixel/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Mitselwixel/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A newspaper front page for Saturday 5 December 2026, drawn entirely in code as a 1024x1024 PNG. The lead story is the truck fire in a Fujian highway tunnel that killed 26 people, with world, Indonesia, markets, science and people coverage, a drawn world map with nine numbered pins, a markets strip and a timeline.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=gtfg5ct9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>

## What the page shows

- **Lead story:** a truck fire in a highway tunnel in Fujian province, China,
  kills 26 people — with a drawn illustration of the tunnel scene
  (emergency lights, smoke, flames, the truck on the road).
- **World:** the attack on the Reko Diq copper-gold mine in Pakistan, the US
  F-16 crash near the Strait of Hormuz, the Russian missile barrage on Kyiv,
  the explosion at the Sarov nuclear research centre, migrants dying off
  Tunisia, and the MI6 chief's figures on Russian casualties in Ukraine.
- **Indonesia:** Jokowi denies the wiretapping, treason and plot claims;
  Papua unrest (62 dead, worst in Wamena with 39); three suspects named in
  the Kendari dormitory attack; the Balikpapan refinery tank R3 fire put out
  in under two hours; a planned 30% toll discount for the Christmas–New Year
  holiday; layoffs across 2026 reaching 80,801 workers.
- **Markets & Science:** markets fall (Dow ~50,761, S&P ~7,297, Nasdaq
  -2.4%), Bitcoin below $50,000, gold up 3.73% on the week, flat US November
  jobs, Tianwen-2 sampling asteroid Kamo'oalewa, lenacapavir reaching
  Zambia, and AI news (Cognition, Qwen4, Nvidia).
- **People:** Mike Waltz named White House press secretary, John Bolton
  sentenced, Ralph Siegel dies in Munich at 81.
- **Also on the page:** a drawn world map with nine numbered pins marking
  story locations, a markets strip, a timeline strip, an index box, and a
  footer naming the sources (BBC, Reuters, AP, NPR, The Guardian,
  The Straits Times — 5 December 2026).

All facts come from the verified story list supplied for this entry; no
numbers were invented.

## How to run

```sh
python3 main.py
```

Requires only the Python standard library — no Pillow, no third-party
packages. The PNG is encoded by hand with `zlib` and `struct`, and all
text is drawn with a small built-in 5x7 bitmap font. Everything on the
page (masthead, headlines, illustration, map, strips) is drawn with
rectangles, lines, circles and polygons; there are no external images or
fonts.

The program writes `/output/entry.png` (1024x1024) and exits 0.
