"""64-Maze Blitz: fastest exact maze solver (pure stdlib).

Each maze becomes one big integer: one bit per cell, with the newline at
the end of every row kept as a wall bit.  That padding means a left or
right step can never wrap into the neighbouring row, so a whole BFS
layer is just four shifts of the frontier integer masked by the cells
not yet visited.  The search starts from whichever endpoint (S or E;
the distance is symmetric) sits nearer an end of the block, in the
orientation that puts it at the low end of the integer, so the frontier
integer stays as short as possible while it grows.  When both endpoints
sit near the block's ends (a corner-to-corner corridor), the opposite
orientation wins instead: the visited region then eats the mask down
from its high end, shrinking every bigint operation as it goes.
"""

import os
import sys

# '#' (35) and '\n' (10) become '0'; '.', 'S' and 'E' become '1', so
# int(block.translate(_BITS), 2) is the open-cell mask.
_BITS = bytes(48 if i in (35, 10) else 49 for i in range(256))


def solve(data):
    nl = data.find(b"\n")
    total = int(data[:nl])
    pos = nl + 1
    answers = []
    append = answers.append
    for _ in range(total):
        nl = data.find(b"\n", pos)
        rows, cols = map(int, data[pos:nl].split())
        start = nl + 1
        size = rows * (cols + 1)
        block = data[start:start + size]
        pos = start + size
        s = block.find(83)  # 'S'
        e = block.find(69)  # 'E'
        top = len(block) - 1
        # Start from the endpoint nearer either end of the block, in the
        # orientation (plain or reversed, a half-turn of the grid) that
        # gives it the smaller bit exponent -- unless both endpoints are
        # near the ends, where the larger exponent (mask shrinking from
        # the top) measured faster.
        near_s = min(s, top - s)
        near_e = min(e, top - e)
        if near_s <= near_e:
            near, far = s, e
        else:
            near, far = e, s
        if (near < top - near) == (near_s * 16 >= top or near_e * 16 >= top):
            block = block[::-1]
            frontier = 1 << near
            target = 1 << far
        else:
            frontier = 1 << (top - near)
            target = 1 << (top - far)
        avail = int(block.translate(_BITS), 2) ^ frontier
        width = cols + 1
        dist = 0
        while True:
            frontier = ((frontier << 1) | (frontier >> 1)
                        | (frontier << width) | (frontier >> width)) & avail
            if not frontier:
                append(-1)
                break
            dist += 1
            if frontier & target:
                append(dist)
                break
            avail ^= frontier
    return answers


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
    else:
        name = None
        data = sys.stdin.buffer.read()
    text = "\n".join(map(str, solve(data))) + "\n"
    if name is None:
        sys.stdout.write(text)
    else:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
