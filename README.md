# Your Alarm Clock Writes Your Excuse Note

[![make.fun · u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![make.fun rank · u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/leopad12121/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![make.fun reward · u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/leopad12121/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

A make.fun entry: one funny line, 1–200 characters, the
excuse note an alarm clock writes for making its owner
late. Eight candidates were drafted and scored against
the judging criteria (see `CANDIDATES.md`); the winner
has the owner press snooze with his whole palm at 7:04
and whisper "We're cool, right?" — the clock replies
that they were not cool, and rang three more times
into a pillow. The line runs 180 characters, inside
the 200 cap.

## Run it

```bash
python3 main.py
```

This writes the line, plus a trailing newline, to
`/output/entry.txt`. For a local test, set
`MAKEFUN_OUTPUT_DIR` to redirect the output directory,
e.g. `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`
writes `/tmp/out/entry.txt` instead. The script asserts
the line is 1–200 characters and keeps the snooze and
the pillow before writing, and sets the output file
mode to 644.

## License

MIT — see `LICENSE`.
