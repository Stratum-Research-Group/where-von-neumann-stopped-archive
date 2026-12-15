"""PROVENANCE NOTE, 2026-12-15.  This file as it stands does NOT reproduce the result it
is named for.  It places the confluent at the top-left corner and the output cell at (0,15),
and that arrangement emits nothing: 0 pulses in 120 steps.  The recorded result, pulses at
4, 39, 74, 109, 144 with gaps of 35, comes from the output cell at (-1,0), directly ABOVE
the confluent at the top-left corner.  See vn29-20261215-0918-b-output.py, which tests every
placement and matches the record.  Left here unchanged, with this note, so the mistake stays
visible.

Gate 1, first half: does a pulse leave the loop at its right edge?

The loop's right-hand edge points down and its bottom edge points left, so a cell beside them
receives nothing - a transmission state only feeds cells that point at it. The only cell in the
loop that can feed an outside cell is the confluent, which fires into cells not directed at it.

So the b- output has to come off the confluent at the top right. That is also where Fig. 17(b)
puts b-: at the right of the block, beside the confluent's end of the chain.
"""
import sys
sys.path.insert(0, "/downloads/vn/code")
from vn29 import *
R, UP, L, DN = 0, 1, 2, 3
def excited(s): return (is_T(s) and t_parts(s)[2] == 1) or (is_C(s) and c_parts(s)[0] == 1)
W, H = 15, 4
def rect():
    order = []
    for c in range(W): order.append((0, c))
    for r in range(1, H): order.append((r, W - 1))
    for c in range(W - 2, -1, -1): order.append((H - 1, c))
    for r in range(H - 2, 0, -1): order.append((r, 0))
    n = len(order); cells = {}
    for i, pos in enumerate(order):
        nxt = order[(i + 1) % n]
        d = (R if nxt[1]-pos[1] == 1 else L if nxt[1]-pos[1] == -1
             else DN if nxt[0]-pos[0] == 1 else UP)
        cells[pos] = C(0, 0) if i == 0 else T(0, d, 0)
    return cells, order
def main():
    cells, order = rect()
    cells[(1, -1)] = T(0, R, 0)          # entry, one row below the corner
    cells[(0, W)] = T(0, R, 0)           # b- output, right of the confluent, pointing away
    g = Grid(dict(cells))
    g.set(1, -1, T(0, R, 1))
    outs, loop = [], []
    for t in range(120):
        outs.append(excited(g.get(0, W)))
        loop.append(sum(1 for p in order if excited(g.get(*p))))
        g.step()
    ones = [i for i, x in enumerate(outs) if x]
    print("loop %d cells, entry one row below the corner, b- output beside the confluent" % len(order))
    print("  loop pulses per step: %s" % "".join(str(min(x,9)) for x in loop[:40]))
    print("  b- output pulses at steps: %s" % ones[:12])
    print("  %d output pulses in 120 steps" % len(ones))
    if len(ones) > 1:
        gaps = sorted(set(b - a for a, b in zip(ones, ones[1:])))
        print("  gaps between output pulses: %s" % gaps)
        print("  loop period measured earlier: 35")
if __name__ == "__main__":
    main()
