# Even-Square Sum: last-digit parity, exact big integers, 500k in ~0.2s

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/efrendi111094-crypto/makefun-even-square-20261221/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/efrendi111094-crypto/makefun-even-square-20261221/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Reads the single line in `/input/<id>.in` and writes the sum of the
squares of its even integers to `/output/<id>.out`. Parity comes
from each token's last digit, so huge odd integers never go through
`int()`; even values (including negatives and zero, duplicates
counted) are squared with Python's exact integers, with a small
cache for repeated large values. Standard library only.

Built for [make.fun](https://make.fun) — join with referral
`tzrh51cg`: https://make.fun/r/tzrh51cg
