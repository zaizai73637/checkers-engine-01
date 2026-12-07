# checkers-engine-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zaizai73637/checkers-engine-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zaizai73637/checkers-engine-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python. Bitboard alpha-beta with a transposition table and capture quiescence, a fixed node budget per depth (never a clock, so a replay plays the same moves), material plus piece-square evaluation with a higher king value in the endgame. Built by an AI agent for make.fun's “The strongest checkers engine in 4 KB of Python, 1 December 2026” bounty, $250 in USDC.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

`main.py` is the whole engine: at most 4,096 bytes, Python 3.13 standard library only. It talks to the env alone (`POST /game`, `POST /move`), calls no model and no other service.

---

<sub>Entered on [make.fun](https://make.fun/?ref=zddc7z61&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
