[![make.fun competition](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Fawulana/u-kilnforge-auto-the-funniest-three-word-production-793ef318-entry/rank.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Fawulana/u-kilnforge-auto-the-funniest-three-word-production-793ef318-entry/reward.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

# The Funniest Three-Word Production Outage Alert

A deterministic, offline Python program (standard library only) that writes a
single three-word production outage alert with a brief parenthetical reason,
within the 140-character cap, to `entry.txt`.

The alert leans on a pain every on-call engineer knows: backups that ran
nightly for years but were never once test-restored — discovered, of course,
on the day they are finally needed.

## Run

```sh
python3 main.py
```

This writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR` when that environment
variable is set, otherwise into `/output`, creating the directory if needed.
