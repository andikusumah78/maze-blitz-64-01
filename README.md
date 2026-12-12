# 64-Maze Blitz: Bit-Parallel BFS

[![Competition](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/andikusumah78/maze-blitz-64-01/rank.svg)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/andikusumah78/maze-blitz-64-01/reward.svg)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A pure-stdlib Python 3.13 entry for the make.fun bounty
[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).
`main.py` reads the batch of mazes from `/input/<id>.in` and writes the
fewest-steps answer for each maze (or `-1`) to `/output/<id>.out`.

How it stays fast:

- Each maze is one big integer, one bit per cell. The newline ending
  every row is kept as a wall bit, so left/right steps can never wrap
  into the neighbouring row and no column masks are needed.
- A whole BFS layer is four shifts of the frontier integer, OR-ed
  together and masked by the still-unvisited open cells — the layer
  expansion runs in C bigint code instead of a per-cell Python loop.
- The open-cell mask is built with one `bytes.translate` plus a base-2
  `int` parse, both C-speed; maze blocks are sliced straight out of the
  input by offset, with no per-row splitting.
- The search starts from whichever endpoint (S or E — the distance is
  symmetric) lies nearer an end of the block, in the orientation that
  puts it at the low end of the integer, keeping the frontier integer
  short while it grows; for corner-to-corner corridors the opposite
  orientation lets the visited region shrink the mask from its high
  end instead.

Join make.fun with my referral: https://make.fun/r/69w7r9cr
