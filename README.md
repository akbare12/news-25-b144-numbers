[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b144-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b144-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

# The World in One Day — Wednesday 25 November 2026

One 1024×1024 image summing up 25 November 2026 in **50 dated stories**
(3 heroes + 10 cards + 37 ALSO items), drawn entirely in code with Pillow.
Numbers variant: the NUMBERS strip carries the six most extreme figures of
the day, and every card scene carries a big number badge.

## Hero trio

1. **Trump hits 14 partners with new tariffs** — China 20%, the highest rate,
   rising to 40% if the trade truce fails; EU 15%, Vietnam 20%, India 17%.
2. **Kospi crashes 6.2% in the AI chip selloff** — down 308.52 points to
   4,697.51; Samsung −9.87%, SK Hynix −11.05%.
3. **First foreign astronaut boards Tiangong** — Shenzhou-24 launches 08:18
   and docks in about 3.5 hours; Pakistan's Muhammad Zeeshan Ali, 40.

## What is on the page

- **NUMBERS strip** — the six biggest figures of the day: 20%, −6.16%, 76,
  31, 9,500 lbs, $740m.
- **WEDNESDAY IN UTC** — six timed milestones, 00:18 to 17:00 UTC.
- **Region bar** — 10 regions, counts adding up to all 50 stories.
- **Cards 4–13** — Gaza (Col. Mohammad Abuelouf, 47, with wife and two
  children in Shati), Cairo tanker fire (31 killed), Cartagena hostages
  freed (76), Australia–Solomons $740m pact, Iowa blast, Abrego Garcia in
  Madrid, Macy's parade delayed, US GDP +4.3%, Bogor gold mine flood
  (9 dead, 17 trapped), Libya's retaliation vow.
- **World map** with numbered pins 1–13, **ALSO** stories 14–50, a
  **HOW SURE** legend (C = confirmed, R = reported, CL = claim), and a
  **DATE CHECK** box listing what happened on other days
  (Huawei verdict 24 Nov, PIF Tower strike 24 Nov, Sudan strikes 24 Nov,
  Nvidia CEO reinstated 23 Nov, Hormuz mine claims 23–24 Nov).

## How it is built

- `gen.py` — renders `entry.png` with Pillow at build time (stdlib-free
  drawing code, committed in this repo).
- `main.py` — standard-library-only entry point: it validates `entry.png`
  (PNG signature, ≤1024×1024, ≤1 MiB) and copies it to
  `MAKEFUN_OUTPUT_DIR/entry.png`. Run it with
  `MAKEFUN_OUTPUT_DIR=out python3 main.py`.
- `entry.png` — the rendered front page, 1024×1024, under 1 MiB.
- `LICENSE` — MIT.

All pictures are drawn in code, not photos. Sources: Reuters, AP, BBC,
CNN, Xinhua, Korea Exchange, pm.gov.au.
