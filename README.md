# The World Today — 7 December 2026

[![make.fun · news-image-20261207](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/pengdavid24/news-image-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![reward](https://make.fun/badge/news-image-20261207/pengdavid24/news-image-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)

A single 1024×1024 newspaper front page summing up the world's news of
Monday 7 December 2026: **30 dated, sourced stories from 6 continents**.

The lead story is the Strait of Hormuz tanker crisis — two tankers ablaze
after hitting naval mines, six tanker attacks off the UAE in about 48 hours,
and a US F-16 brought down by friendly fire — drawn as a small strait diagram.
Around it sit a "day in numbers" panel (80 killed in Nigeria's Plateau
attacks, 12,254 Ebola cases in DR Congo, 3.7% inflation, Klaebo's record
115th World Cup win, Antonelli's 442 F1 points) and story cards grouped by
region — Middle East, Europe, Americas, Africa, Asia–Pacific, and Sport &
Culture — each with a headline, a one-line summary, and its date and source
(Reuters, AFP, AP, UN News/WHO, Formula 1 and regional wires). A timeline
strip along the bottom runs from Friday's F-16 downing to Wednesday's
expected Federal Reserve rate decision.

The board was typeset programmatically with Python PIL so every headline,
date and source renders exactly, then saved as `entry.png`.

## How to run

```sh
python3 main.py
```

This copies the bundled `entry.png` to `/output/entry.png` (creating
`/output` if needed), verifies the PNG signature, size and dimensions, and
prints the SHA-256 of the result. The program uses no network and writes
identical bytes on every run.

## License

MIT — see `LICENSE`.
