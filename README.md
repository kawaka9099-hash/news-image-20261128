# THE WORLD TODAY — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/kawaka9099-hash/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/kawaka9099-hash/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A code-drawn newspaper front page summing up the world's news of
**Saturday 28 November 2026**, built for the
[make.fun bounty "Sum up 28 November's world news in one image"](https://make.fun/bounty/news-image-20261128).

## What it shows

- **Lead story:** the school blast in Kunar, Afghanistan — seven pupils killed, about 97 injured.
- **Taiwan:** local elections (KMT 11, DPP 10) and a referendum vote to bring back nuclear power.
- **Australia:** a landslide in Victoria ends 12 years of Labor rule.
- **A world map** with numbered markers for the day's stories, an **In Brief** column, and a **Date Check** box listing notable recent stories deliberately left out because they happened on an earlier day (Germany's budget, the Kenya cult verdict, OpenAI v Apple, the Myanmar school strike).

Every story was checked against two or more news sources; claims are labelled as claims.

## How it is built

`main.py` (Python 3.13, standard library only) draws the whole page — a 5x7 bitmap font, vector shapes, a hand-written PNG encoder — and writes `entry.png` (1024x1024, under 1 MiB). No network, no dependencies, deterministic: two runs produce byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see [LICENSE](LICENSE).
