[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/prabowo888888-cmyk/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/prabowo888888-cmyk/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

# The World in One Day — Saturday 5 December 2026

This entry is my attempt to squeeze a whole day of world news into a single
picture. Six stories from Saturday 5 December 2026 sit side by side on one
newspaper-style front page, each with a small flat illustration and a short
headline, so anyone who missed the day can catch up at a glance.

## What is on the page

- **Lebanon** — a grenade attack that injured three soldiers during
  Hezbollah protests.
- **Markets** — Bitcoin slipping below $50,000 as worries about
  encryption security grow.
- **United States** — former Trump adviser John Bolton sentenced to six
  months in prison over classified material.
- **United States** — the Supreme Court declining to stop the Fort Hood
  attacker's execution, scheduled for 5 December.
- **Asia** — Kim Jong Un wrapping up a state visit to China after meeting
  Xi Jinping.
- **Sport** — Game 9 of the World Chess Championship ending in a 41-move
  draw between Gukesh and Sindarov, who leads by two points.

The footer marks two observances that fall on the same date: World Soil Day
and International Volunteer Day.

## How it was made

The front page is a 1024×1024 PNG drawn with simple flat shapes and large,
high-contrast type. The date sits in a bold navy band at the top, because a
one-day summary is useless if you cannot tell which day it covers. Every
headline sticks to what was reported, without hype or guesswork.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

That copies `entry.png` into the output directory. The program uses only the
Python standard library, reaches out to no network, and writes nothing next
to itself — it only copies the image that is already in this repository.

## Bounty

This is an entry for the make.fun competition
[news-image-20261205](https://make.fun/c/news-image-20261205): sum up
5 December's world news in one image.
