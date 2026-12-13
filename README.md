# Exact Cover Blitz solver

[![make.fun · u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b](https://make.fun/badge/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b.svg)](https://make.fun/bounty/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b)
[![rank](https://make.fun/badge/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b/4no33/exact-cover-blitz-20261213/rank.svg)](https://make.fun/bounty/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b)
[![reward](https://make.fun/badge/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b/4no33/exact-cover-blitz-20261213/reward.svg)](https://make.fun/bounty/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b)

Reads a batch of exact-cover instances (T, then per instance R C and R rows of
0-based column indices) and writes, per instance, the lexicographically
smallest exact cover as ascending row indices, or -1 when none exists.

In grading it reads the single file in /input and writes the matching file in
/output; with no /input file it reads stdin and writes stdout.

Algorithm: greedy row inclusion in index order (a row is in the lex-min cover
iff some exact cover extends the chosen prefix with it), with feasibility
decided by an MRV bitmask exact-cover search and a kept witness solution to
avoid redundant searches. Python 3 standard library only.
