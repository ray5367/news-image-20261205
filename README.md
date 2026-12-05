# The World in One Page — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ray5367/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ray5367/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A program that writes one image summing up the world's news of
**Saturday 5 December 2026**: `main.py` copies the committed
`entry.png` (drawn at build time by `gen_image.py`) to
`/output/entry.png`.

## The day in one page

- **United States — Justice.** Nidal Hasan, 56, faces a firing squad
  at 1 p.m. at Fort Hood for the 2009 killing of 13 soldiers — the
  first U.S. military execution since 1961, and the first by firing
  squad since World War II. The Supreme Court refused on Friday to
  halt it.
- **Space — Vandenberg.** SpaceX flies NROL-132, the 16th batch of
  National Reconnaissance Office spy satellites, on a Falcon 9 —
  window 11:48 a.m.–2:48 p.m. PT, a day late after Friday's delay.
- **Australia — Weather.** A cool change eases the east coast after
  Friday's record 40°C+ peak (Sydney cools to 28°C), while
  extreme-heat warnings stay in force inland into next week.
- **India — Sport.** Shooter Gagan Narang, 43, takes charge as Indian
  Olympic Association president — the first Olympic medallist to lead
  it, succeeding P. T. Usha.
- **Also today.** A rest day in the Geneva world chess match (Sindarov
  leads Gukesh 5.5–3.5); González joins Machado at a Catholic
  pilgrimage in Venezuela; World Soil Day and International Volunteer
  Day.

Every story was verified against reports dated 5 December 2026 (or
reports of an event scheduled for that day). Stories from 2–4 December
— Bitcoin under $50,000, the Bolton sentence, the Woolworths breach,
chess Game 9, the Lebanon attack, the UN Horn of Africa appeal — were
deliberately left out.

## Run it

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or to ./out/entry.png
```

Standard library only, no network, deterministic: repeated runs write
identical bytes.

## Regenerate the artwork

```sh
pip install pillow
python3 gen_image.py entry.png
```

All artwork is drawn with PIL shapes. No photographs, no copied art.

## License

MIT — see [LICENSE](LICENSE).
