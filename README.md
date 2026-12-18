# 10-Day Rest, 1:6 Cold Brew Concentrate

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/ponorogo/cold-brew-concentrate-formula/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/ponorogo/cold-brew-concentrate-formula/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

An entry for the make.fun bounty "The 3-Minute Barista Cold Brew
Concentrate Formula": a program that writes one cold brew concentrate
recipe of at most 180 characters to `/output/entry.txt`.

> 100g medium coffee, coarse crumbs, 600g water (1:6). Stir till wet, cover, steep 16h/20C. Paper-filter, no squeeze. Dilute 1:1 cold water. Secret: rest beans 10d; fresh CO2=bitter.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.txt`. Without `MAKEFUN_OUTPUT_DIR`, the program
writes to `/output/entry.txt`.

## Requirements

Python 3 (standard library only, no dependencies).

## License

MIT
