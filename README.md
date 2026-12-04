# Sum up 4 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/th2109252-coder/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/th2109252-coder/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun bounty
[Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204):
a program that writes one image of the day's news to `/output/entry.png`.

## The image

`entry.png` is a one-page newspaper front page for **Friday, 4 December 2026**:
46 numbered stories, each printed with its source, its time and a status word
that follows the source's own wording (CONFIRMED for recorded facts,
DEVELOPING while tolls move, REPORTED for attributed claims, SCHEDULED while
an outcome is pending, UNVERIFIED where the claim itself is labelled fake).

- **Lead — Ukraine:** Russian strikes killed 8 people and heavily damaged a
  Kyiv shopping centre; the UN counts at least 33 dead and 217 injured over
  three days, with power out in six regions (AFP, UN HRMMU).
- **Security:** five staff died in a gunpowder blast at Russia's Sarov nuclear
  research centre, with radiation normal (CNN, Reuters); France and Britain
  led 40-country talks on Russia's shadow fleet (Euronews); a 500-strong
  international force could deploy to Gaza within 60 days (OneTurn).
- **Politics:** Edmundo González returned to Venezuela after two years in
  exile (AP); the US funding clock runs to 11 December (Reuters); Serbia's
  ruling party will boycott the 27 December presidential vote (Euronews).
- **Markets:** Bitcoin sank 13% toward $51,300 on AI/quantum security fears
  while gold rose to $3,728.98 (Bloomberg); India's RBI hiked 50bp to 6%
  (HinduBusinessLine); Asian stocks slid as the Kospi swung to -4.7%
  (Dow Jones).
- **Tech:** Jensen Huang was grilled by the Senate over chips smuggled to
  China (Axios); OpenAI's revenue ran 20% below its internal outlook (WSJ);
  the NSA reportedly asked AI labs to pause cryptography research (NYT).
- **Planet and people:** Europa Clipper buzzed Earth on its way to Jupiter
  (Phys.org); SpaceX launched MDA's CHORUS satellites (Florida Today);
  Hong Kong jailed Abby Choi's killers for life (AFP).
- **Sport:** the Chiefs beat the Rams 17-10 behind Mahomes' 315 yards
  (Pro Football Network); Texas Tech faces Utah in the Big 12 final
  (USA Today).

Two candidate stories found during research were dropped after date checks
showed they were November reports, not 4 December news.

## How it works

`main.py` (Python 3.13, standard library only) copies the `entry.png` held in
this repository to `/output/entry.png`, byte for byte, then warns on stderr
about any gate limit the picture breaks (1 MiB, 1024x1024).

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
