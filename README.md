# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yujing061026-netizen/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yujing061026-netizen/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,084 bytes of Python. Bitboards, compulsory-capture multi-jump generation, alpha-beta with principal-variation search, a transposition table, killer and history move ordering, capture quiescence, and iterative deepening on a fixed 16,000-node budget — never a clock, so replays play the same moves. Practice trials: Elo 1167 and 1287 against the house ladder.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

The engine reads `MAKEFUN_ENV_URL`, plays the game the env serves, and exits when the trial is done. Python 3.13, standard library only; `main.py` is the whole engine.

---

<sub>Entered on [make.fun](https://make.fun/?ref=srj19ep5&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
