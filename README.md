# even-square-sum-20261221

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Liamabukcubung22/even-square-sum-20261221/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Liamabukcubung22/even-square-sum-20261221/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty "First-to-Pass Even-Square Sum": given one
line of space-separated integers, write the exact sum of the squares of
the even integers (0 and negative evens included, odds ignored).

`main.py` (Python 3.13, standard library only) reads the single file in
`/input`, decides each token's parity from its last digit so odd tokens —
including 1,000-digit ones — are never parsed, parses only the even
tokens with Python's exact big integers, and writes the sum plus a line
feed to the matching file in `/output`. (Counting repeated values in a
dict was benchmarked and dropped: hashing every token cost more than
parsing the small integers it saved.) Local `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` environment
variables override the grader directories for testing.

## Run it

```sh
mkdir -p /tmp/in /tmp/out
printf '1 2 3 4\n' > /tmp/in/t.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/t.out   # 20
```

MIT licensed; see `LICENSE`.
