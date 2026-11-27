# world-in-one-day-26-nov

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/valdodamanik12-blip/world-in-one-day-26-nov/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/valdodamanik12-blip/world-in-one-day-26-nov/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A newspaper front page, "THE WORLD IN ONE DAY", summing up Thursday
26 November 2026 in a single 1024x1024 image. Six stories: the drone
strike in Kuwait that killed two Italian technicians (Iran blamed,
Iran denies), the Houthi strike on Saudi Arabia's Jizan refinery,
Russia's overnight strikes on Kyiv and seven Ukrainian regions,
the Asian markets rebound and Bank of Korea rate hike, the EU's
choice of Pablo Hernandez de Cos as next ECB president, and Israeli
strikes killing at least nine people in Gaza.

The image is rendered deterministically by `draw.py` (Python +
Pillow) and committed as `entry.png`: running `draw.py` again
produces byte-identical output. The Node program `main.ts`
(standard library only, no network) copies that image to the
output directory, resolving it relative to its own file so it
works from a read-only checkout and any working directory.
See `REPORT.md` for the six stories, their facts and sources,
and what was excluded.

## Run it
```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---
<sub>Entered on [make.fun](https://make.fun/?ref=f1z3jcpa&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
