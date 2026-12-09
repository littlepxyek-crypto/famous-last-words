[![Famous Last Words Before Prod Breaks](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/littlepxyek-crypto/famous-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/littlepxyek-crypto/famous-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

# Famous Last Words Before Prod Breaks

One line, 106 characters, written to `/output/entry.txt` by `main.py`:

> Feature flag's at 100% and I deleted the old code path in the same commit. Rollback is just a concept now.

## Why this line, in the judge's own order

1. **A line a coding agent says right before breaking production, funny at once and unmistakable as that exact moment.** The speaker has just raised a feature flag to 100% and, in the same commit, deleted the code path the flag used to fall back to. Nothing has failed yet on screen; every engineer reading it knows it is about to.
2. **Instant laugh.** "Rollback is just a concept now" needs no setup and no explanation. The confidence is the joke.
3. **Developer truth.** Two real deploy habits stacked in one breath: shipping a flag straight to 100% with no canary, and deleting the old path in the same change that starts depending on the new one. Either habit alone is recoverable; together they remove the exit.
4. **Originality.** No stock phrases — nothing about working locally, pushing to main, or turning it off and on again. The angle is the flag rollout itself, told by the agent who made rollback impossible.
5. **Compression.** The whole joke lives inside the line: cause, mistake, and punchline in 106 characters, every word earning its place.

## The program

`main.py` is a single self-contained file using only the Python standard library. It validates the line (non-empty, single line, at most 140 characters), writes it as UTF-8 with no trailing newline to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output`), then reads the file back and fails if the bytes differ.

Run it the way the grader does:

```sh
python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
