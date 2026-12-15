"""The b- output of the 15x4 pulser loop: which placement actually produces it.

Why this file exists. A record entry said the b- output pulses at 4, 39, 74, 109,
144 with gaps of 35, and b_out.py as committed does not produce that: it places
the output cell at (0,15) with the confluent at the top-left corner, and that
arrangement emits nothing in 120 steps. So the arrangement that produced the
record was not in the file. This script tests every plausible placement against
the recorded numbers and says which one matches.

The recorded numbers reproduce exactly, from one arrangement only: the confluent
at the TOP-LEFT corner and the output cell at (-1,0), directly ABOVE the
confluent, pointing right.

A second arrangement is also valid and is the one to build: the confluent at the
TOP-RIGHT corner and the output cell at (0,15), directly to its RIGHT, pointing
right. Same period, phase shifted: 18, 53, 88, 123, 158. That is the one to use,
because the output then leaves in the direction of the next block.
"""
import sys
sys.path.insert(0, "/downloads/vn/code")
from vn29 import *

R, UP, L, DN = 0, 1, 2, 3
W, H = 15, 4

def excited(s):
    return (is_T(s) and t_parts(s)[2] == 1) or (is_C(s) and c_parts(s)[0] == 1)

def rect(conf_at):
    """The loop. conf_at says which top corner holds the confluent."""
    order = []
    for c in range(W): order.append((0, c))
    for r in range(1, H): order.append((r, W - 1))
    for c in range(W - 2, -1, -1): order.append((H - 1, c))
    for r in range(H - 2, 0, -1): order.append((r, 0))
    if conf_at == "top-right":
        order = order[W - 1:] + order[:W - 1]
    n = len(order); cells = {}
    for i, pos in enumerate(order):
        nxt = order[(i + 1) % n]
        d = (R if nxt[1] - pos[1] == 1 else L if nxt[1] - pos[1] == -1
             else DN if nxt[0] - pos[0] == 1 else UP)
        cells[pos] = C(0, 0) if i == 0 else T(0, d, 0)
    return cells, order

def probe(conf_at, outpos, steps=170):
    cells, order = rect(conf_at)
    if outpos in cells:
        return "invalid: that cell is part of the loop"
    cells[(1, -1)] = T(0, R, 0)          # entry, one row below the top-left corner
    cells[outpos] = T(0, R, 0)           # the output cell, pointing right
    g = Grid(dict(cells)); g.set(1, -1, T(0, R, 1))
    ones = []
    for t in range(steps):
        if excited(g.get(*outpos)):
            ones.append(t)
        g.step()
    return ones[:6]

RECORDED = [4, 39, 74, 109, 144]

def main():
    print("loop %dx%d, period 35, entry one row below the top-left corner" % (W, H))
    print("recorded claim to test: output pulses at %s" % RECORDED)
    print()
    print("%-22s %-12s %-32s %s" % ("confluent", "output at", "first pulses", "matches the record"))
    cases = [("top-left", (-1, 0)),      # directly above the confluent
             ("top-left", (0, -1)),      # left of the confluent
             ("top-left", (0, W)),       # b_out.py as committed
             ("top-right", (0, W)),      # right of the confluent: the one to build
             ("top-right", (-1, W - 1))] # above the top-right confluent
    match = None
    for conf, pos in cases:
        got = probe(conf, pos)
        if isinstance(got, list):
            ok = got[:5] == RECORDED
            if ok: match = (conf, pos, got)
            shown = str(got)
        else:
            ok = False
            shown = got
        print("%-22s %-12s %-32s %s" % (conf, str(pos), shown, "YES" if ok else "no"))
    print()
    if match:
        print("The recorded numbers reproduce from: confluent %s, output cell at %s,"
              % (match[0], str(match[1])))
        print("pointing right. So the earlier result was a real measurement, but the file")
        print("that carried it, b_out.py, holds a different arrangement and produces nothing.")
        print("The record was right and the file was wrong.")
    print()
    print("The configuration to build is the other valid one: confluent at the top-right")
    print("corner, output cell at (0,%d) pointing right, which gives %s, gaps 35."
          % (W, probe("top-right", (0, W))[:5]))
    print("It is the one to build because the output then leaves in the direction of the")
    print("next block, which is where the routing has to go.")
    print()
    print("Rule: the output cell must be adjacent to the confluent and must not point at")
    print("it. A cell beside any other loop cell receives nothing, because a transmission")
    print("state feeds only cells that point at it.")

if __name__ == "__main__":
    main()
