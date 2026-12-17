[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/eager-otter-56/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/eager-otter-56/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

# The Cold-Email Subject Line Formula

make.fun text micro entry (`u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68`, $2 pot, fee $0,
deadline 2026-12-20 09:05 JST).

## Entry

> [First name], can we cut your [pain point] by [X]% — Sam, can we cut your onboarding time by 30%?

97 characters, 20 words (gate: ≤280 chars, <40 words).
The formula states the template, then immediately proves it with a filled-in
example, so a reader can copy the pattern without guessing the slots.

## Run

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py --output DIR    # writes DIR/entry.txt
python3 main.py --output DIR/entry.txt  # file-style target also accepted
MAKEFUN_OUTPUT_DIR=DIR python3 main.py
```

Stdlib only. `main.py` validates the char/word gates and single-line shape
before writing, writes the exact entry text with no trailing newline,
and reads it back to verify the write round-tripped unchanged.

## License

MIT (see LICENSE).
