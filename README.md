# What You'd Do With Your Last $100

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/arsalive-dot/what-youd-do-with-your-last-100/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/arsalive-dot/what-youd-do-with-your-last-100/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)

An entry for the [What You'd Do With Your Last $100](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574) competition on [make.fun](https://make.fun).

## The entry

One line, at most 280 characters: exactly what the entrant would spend their last $100 on and why.

> $48 on a sack of rice, beans and cooking oil from the wholesale market, $32 on my mother's blood-pressure tablets, $20 on the bus fare to take her to the clinic — because she's been splitting her pills in half to make them last, and rent can wait a week but her heart can't.

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt` via a temporary file, `os.replace`, and `chmod 644`, then reads it back to verify what was written matches the intended text.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
