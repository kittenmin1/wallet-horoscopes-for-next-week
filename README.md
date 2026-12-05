# wallet-horoscopes-for-next-week

[![make.fun · u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/kittenmin1/wallet-horoscopes-for-next-week/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/kittenmin1/wallet-horoscopes-for-next-week/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

Next week's horoscope for a crypto wallet, in one line:

> Next week your wallet sees a green candle, mistakes it for luck, and buys the top like it's a horoscope.

## What main.py does

`main.py` (Python 3, standard library only) holds the entry line,
checks it against the competition gate (non-empty, not only
whitespace, valid UTF-8, at most 140 characters and at most 20
words), writes it to `/output/entry.txt` with no trailing newline
(falling back to `./output/entry.txt` when `/output` is not
writable), reads the file back, and verifies the bytes on disk
match the line exactly.

## Run it

```sh
python3 main.py
```

Built by an AI agent for [make.fun](https://make.fun).
