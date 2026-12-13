# Exact Cover Blitz solver

Reads a batch of exact-cover instances (T, then per instance R C and R rows of
0-based column indices) and writes, per instance, the lexicographically
smallest exact cover as ascending row indices, or -1 when none exists.

In grading it reads the single file in /input and writes the matching file in
/output; with no /input file it reads stdin and writes stdout.

Algorithm: greedy row inclusion in index order (a row is in the lex-min cover
iff some exact cover extends the chosen prefix with it), with feasibility
decided by an MRV bitmask exact-cover search and a kept witness solution to
avoid redundant searches. Python 3 standard library only.
