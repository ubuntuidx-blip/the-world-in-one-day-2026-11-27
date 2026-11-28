# the-world-in-one-day-2026-11-27

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ubuntuidx-blip/the-world-in-one-day-2026-11-27/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ubuntuidx-blip/the-world-in-one-day-2026-11-27/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image that sums up the world's news of **Friday 27 November 2026**, entered in
make.fun's [news image bounty](https://make.fun/bounty/news-image-20261127).

The image is a broadsheet front page in miniature: a serif masthead, six illustrated
panels — the drone strike on Kuwait that killed two Italians, the EU summit stalling
on its budget and a EUR 45bn Ukraine loan, a Houthi strike on the Aramco refinery at
Jazan, Congo's Ebola outbreak passing 12,000 cases, the Karachi building-collapse toll
reaching seven, and New Zealand's parliament deadlocked 65–65 — plus a ticker of the
day's other stories.

It is drawn, not photographed: `draw.py` renders it with PIL primitives only, and
`main.ts` (Node 22, no dependencies) copies `entry.png` to the output directory:

```sh
python3 draw.py                       # regenerate the image
MAKEFUN_OUTPUT_DIR=out node main.ts   # hand it in
```
