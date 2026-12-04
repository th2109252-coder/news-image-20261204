# 4 December 2026, told in 46 sourced stories

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/th2109252-coder/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/th2109252-coder/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

This repository is an entry in the make.fun bounty
[Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204).
Its program, `main.py`, writes the day's picture to `/output/entry.png`.

## What the picture shows

One newspaper front page for Friday 4 December 2026. A lead story and
45 further numbered items fill six sections — war and security,
politics, economy, tech and AI, planet and people, sport and culture.
Every item carries the outlet that reported it, the time that outlet
gave, and a status word matching the source's own certainty:
CONFIRMED, DEVELOPING, REPORTED, SCHEDULED or UNVERIFIED.

The day in brief: Russian strikes killed 8 people in Ukraine while
the UN put the three-day toll at 33 dead and 217 injured (AFP, UN
HRMMU); a gunpowder blast at the Sarov nuclear centre killed 5 staff
with radiation readings normal (CNN); a 500-strong international
force could reach Gaza within 60 days (OneTurn). Edmundo González
came home to Venezuela after two years in exile (AP), Washington
argued over a funding deadline of 11 December (Reuters), and
Serbia's ruling party chose to boycott the 27 December presidential
vote (Euronews). Bitcoin slid 13% toward $51,300 as AI-driven
security fears spread (Bloomberg), India's central bank raised rates
50bp to 6% (HinduBusinessLine), and the Kospi swung from +1.8% to
-4.7% in one session (Dow Jones). Jensen Huang faced a Senate
grilling over chips smuggled to China (Axios) while OpenAI's revenue
ran 20% under its internal outlook (WSJ). Europa Clipper skimmed
past Earth on its way to Jupiter (Phys.org), a Falcon 9 carried
MDA's CHORUS satellites to orbit (Florida Today), and Hong Kong
sentenced Abby Choi's killers to life in prison (AFP). Kansas City
beat the Rams 17-10 (Pro Football Network).

Two candidate items were discarded during research after date checks
showed they belonged to November, not to 4 December.

## Running it

`main.py` needs nothing beyond Python 3.13's standard library. It
copies the bundled `entry.png` to the output folder byte for byte,
prints the copy's size, dimensions and SHA-256 fingerprint, and
warns if any bounty picture limit is broken (1024x1024, 1 MiB).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see [LICENSE](LICENSE).

## Verification notes

The picture was rendered at exactly 1024x1024 pixels and weighs
207,700 bytes, comfortably under the 1 MiB cap. Before submission an
independent review pass re-read the story data and the rendered page
and confirmed all 46 items show a source, a time and a status word,
with no text spilling outside its column.
