#!/usr/bin/env python3
"""Four-gate, three-stage cyclic thermometer counter on von Neumann's 29-state automaton.

Extends chain3.py (left untouched) by adding gate_4 at (2, 57) (uniform local offset 15 from B3 at
cols 42..55) and routing its clear bus left along row -2, with two downward C00 tap confluents at
(-2, 41) -> B3 a- (0, 41) and (-2, 20) -> B2 a- (0, 20) on the way to B1 a- at (0, -1).

Follows the brief's measurement discipline:
  1. Runs the existing 26x4 clock (P = 57, gcol = 15) FIRST to measure L_ret directly and show the
     measured failure on P = 57 before changing any clock dimension.
  2. Applies margin_single = 2h - 2*delta - 20 (delta = gcol - w) with the measured +87-step
     three-stage round-trip extension (+43 outbound along row 5 to gate_4, +44 inbound along row -2
     from gate_4 including the two 2-step tap confluents), verifies the switches at h = 4 and h = 6,
     and runs two full cycles (pulses 1..9: 0, 1, 2, 3, 0, 1, 2, 3, 0) at 10-cell margin (73x4, P=151).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vn29 import Grid, T, C, NAMES, DIR_RIGHT, DIR_UP, DIR_DOWN, DIR_LEFT
import pp1

R, UP, DN, L = DIR_RIGHT, DIR_UP, DIR_DOWN, DIR_LEFT
ROW0 = 10
GCOL = 15
GATE2, B2C = 15, 21      # B1 at 0..13, gate_2 at 15, B2 at 21..34
GATE3, B3C = 36, 42      # gate_3 at 36 (36 - 21 = 15), B3 at 42..55
GATE4 = 57               # gate_4 at 57 (57 - 42 = 15), uniform local offset 15


def clock(w, h, x0):
    order = []
    for c in range(w): order.append((ROW0, x0 + c))
    for r in range(1, h): order.append((ROW0 + r, x0 + w - 1))
    for c in range(w - 2, -1, -1): order.append((ROW0 + h - 1, x0 + c))
    for r in range(h - 2, 0, -1): order.append((ROW0 + r, x0))
    order = order[w - 1:] + order[:w - 1]
    cells = {}
    for i, pos in enumerate(order):
        nxt = order[(i + 1) % len(order)]
        d = (R if nxt[1] - pos[1] == 1 else L if nxt[1] - pos[1] == -1
             else DN if nxt[0] - pos[0] == 1 else UP)
        cells[pos] = C(0, 0) if i == 0 else T(0, d, 0)
    cells[(ROW0 + 1, x0 - 1)] = T(0, R, 0)
    cells[(ROW0, x0 + w)] = T(0, R, 0)
    return cells


def build(w=26, h=4, use_east_d=True):
    x0 = GCOL - w                     # clock confluent pinned at col 14 (GCOL - 1)
    c = {}
    c.update(pp1.build(0))            # B1: cols 0..13
    c.update(pp1.build(B2C))          # B2: cols 21..34
    c.update(pp1.build(B3C))          # B3: cols 42..55
    c.update(clock(w, h, x0))

    # Stage 2 arming gate at (2, 15)
    for col in range(14, GATE2):
        c[(2, col)] = T(0, R, 0)
    c[(2, GATE2)] = C(0, 0)
    for col in range(GATE2 + 1, B2C):
        c[(2, col)] = T(0, R, 0)

    # Clock distribution from (10, 15) up to 3-way tap confluent at (5, 15)
    c[(ROW0, GATE2)] = T(0, UP, 0)
    for r in range(ROW0 - 1, 5, -1):
        c[(r, GATE2)] = T(0, UP, 0)
    c[(5, GATE2)] = C(0, 0)
    for r in (4, 3):
        c[(r, GATE2)] = T(0, UP, 0)
    for col in range(-1, GATE2):
        c[(5, col)] = T(0, L, 0)
    for r in (5, 4, 3):
        c[(r, -1)] = T(0, UP, 0)
    c[(2, -1)] = T(0, R, 0)           # B1 a+

    # Stage 3 arming gate at (2, 36); (5, 36) becomes a tap confluent to continue right to gate_4
    for col in range(B2C + 14, GATE3):
        c[(2, col)] = T(0, R, 0)
    c[(2, GATE3)] = C(0, 0)
    for col in range(GATE3 + 1, B3C):
        c[(2, col)] = T(0, R, 0)
    for col in range(GATE2 + 1, GATE3):
        c[(5, col)] = T(0, R, 0)
    c[(5, GATE3)] = C(0, 0)
    for r in (4, 3):
        c[(r, GATE3)] = T(0, UP, 0)

    # Stage 4 clear gate at (2, 57) = B3's b AND clock pulse 4
    for col in range(B3C + 14, GATE4):
        c[(2, col)] = T(0, R, 0)
    c[(2, GATE4)] = C(0, 0)
    for col in range(GATE3 + 1, GATE4):
        c[(5, col)] = T(0, R, 0)
    for r in (5, 4, 3):
        c[(r, GATE4)] = T(0, UP, 0)

    # Row -2 clear bus (leaving row -1 empty as guard band above row-0 confluents)
    if use_east_d:
        out_col = GATE4 + 1           # d4 = (2, 58), matching single-block d = (2, gcol+1)
        for r in (2, 1, 0, -1):
            c[(r, out_col)] = T(0, UP, 0)
        d4_pos = (2, out_col)
    else:
        out_col = GATE4               # spare North face (1, 57) directly off gate_4
        for r in (1, 0, -1):
            c[(r, out_col)] = T(0, UP, 0)
        d4_pos = (1, out_col)

    for col in range(out_col, -1, -1):
        c[(-2, col)] = T(0, L, 0)

    # Downward tap 1 at (-2, 41) -> B3 a- at (0, 41)
    c[(-2, B3C - 1)] = C(0, 0)
    c[(-1, B3C - 1)] = T(0, DN, 0)
    c[(0, B3C - 1)] = T(0, R, 0)

    # Downward tap 2 at (-2, 20) -> B2 a- at (0, 20)
    c[(-2, B2C - 1)] = C(0, 0)
    c[(-1, B2C - 1)] = T(0, DN, 0)
    c[(0, B2C - 1)] = T(0, R, 0)

    # End of bus at (-2, -1) -> B1 a- at (0, -1)
    c[(-2, -1)] = T(0, DN, 0)
    c[(-1, -1)] = T(0, DN, 0)
    c[(0, -1)] = T(0, R, 0)
    return c, x0, d4_pos


def simulate(w, h, pulses_wanted=9, use_east_d=True):
    P = 2 * (w + h) - 3
    steps = (pulses_wanted + 1) * P + 100
    init, x0, d4_pos = build(w, h, use_east_d)
    g = Grid(dict(init))
    d4_hits, am1, am2, am3 = [], [], [], []
    boundaries = []
    for t in range(steps):
        g.set(ROW0 + 1, x0 - 1, T(0, R, 1) if t == 0 else T(0, R, 0))
        b1 = int(pp1.excited(g.get(2, 13)))
        b2 = int(pp1.excited(g.get(2, B2C + 13)))
        b3 = int(pp1.excited(g.get(2, B3C + 13)))
        if pp1.excited(g.get(ROW0, GCOL)):
            g3s = (NAMES[g.get(2, 12)], NAMES[g.get(2, B2C + 12)], NAMES[g.get(2, B3C + 12)])
            boundaries.append((len(boundaries) + 1, t, (b1, b2, b3), b1 + b2 + b3, g3s))
            if len(boundaries) >= pulses_wanted:
                # Step a few more ticks if needed to capture first L_ret on P=57
                if d4_hits and am1:
                    break
        if pp1.excited(g.get(*d4_pos)): d4_hits.append(t)
        if pp1.excited(g.get(0, B3C - 1)): am3.append(t)
        if pp1.excited(g.get(0, B2C - 1)): am2.append(t)
        if pp1.excited(g.get(0, -1)): am1.append(t)
        g.step()
    lret = (am1[0] - d4_hits[0]) if (d4_hits and am1) else None
    stray = [p for p in g.cells if p not in init and p != (ROW0 + 1, x0 - 1)]
    return dict(w=w, h=h, P=P, delta=GCOL - w, lret=lret, d4=d4_hits,
                am3=am3, am2=am2, am1=am1, boundaries=boundaries[:pulses_wanted],
                stray=len(stray))


def main():
    print("1. BASELINE MEASUREMENT ON 26x4 CLOCK (P = 57, gcol = 15, delta = -11)")
    r57 = simulate(26, 4, pulses_wanted=9, use_east_d=True)
    r57_north = simulate(26, 4, pulses_wanted=9, use_east_d=False)
    print("   d4 (2,58) first at t=%d -> B3 a- at t=%d (+%d), B2 a- at t=%d (+%d), B1 a- at t=%d (+%d)"
          % (r57["d4"][0], r57["am3"][0], r57["am3"][0] - r57["d4"][0],
             r57["am2"][0], r57["am2"][0] - r57["d4"][0],
             r57["am1"][0], r57["lret"]))
    print("   Measured L_ret (d4=(2,58) -> B1 a-=(0,-1), with two 2-step tap confluents): %d steps" % r57["lret"])
    print("   (From gate_4 spare North face (1,57) -> B1 a-=(0,-1): %d steps)" % r57_north["lret"])
    print("   Armed counts at pulses 1..9 on P=57: %s  -> FAILS TO CLEAR (saturates at 3)"
          % [b[3] for b in r57["boundaries"]])
    print()

    print("2. CLOCK-SIZE SWITCHES FROM margin_single = 2h - 2*delta - 20 (delta = 15 - w)")
    for w, h, note in [
        (64, 4, "P=133 < 134 gate_2 cutoff -> gate_2 misfires on pulse 5"),
        (65, 4, "P=135 >= 134 gate_2 cutoff -> clears internally, B1 still falling at (10,15) t_5"),
        (67, 4, "P=139 < 141 pulse-boundary readout -> B1 has 2 steps left at (10,15) t_5"),
        (68, 4, "P=141 == pulse-boundary readout switch (h=4)"),
        (66, 6, "P=141 == pulse-boundary readout switch (h=6, confirming 2h height term)"),
        (70, 4, "P=145 == full G3=('C00','C00','C00') reconstruction before (10,15) t_5"),
        (73, 4, "P=151 == +10-cell margin above P=141 readout (+6 above full C00)"),
        (75, 4, "P=155 == +10-cell margin above P=145 full G3=C00 quiescence"),
    ]:
        res = simulate(w, h, pulses_wanted=9)
        counts = [b[3] for b in res["boundaries"]]
        g3_p5 = res["boundaries"][4][4]
        print("   %2dx%d (delta=%3d, P=%3d): L_ret=%d  counts=%s  pulse-5 G3=%s  [%s]"
              % (w, h, res["delta"], res["P"], res["lret"], counts, g3_p5, note))
    print()

    print("3. TWO-CYCLE PULSE-BOUNDARY TABLE ON 73x4 (P = 151, delta = -58, 10-cell readout margin)")
    r73 = simulate(73, 4, pulses_wanted=9)
    for idx, t, tup, cnt, g3s in r73["boundaries"]:
        print("   pulse %d  t=%4d  armed (B1,B2,B3)=%s  count=%d  G3=%s" % (idx, t, tup, cnt, g3s))
    print("   stray cells built outside footprint: %d" % r73["stray"])
    ok = (r57["lret"] == 67
          and [b[3] for b in r57["boundaries"]] == [0, 1, 2, 3, 3, 3, 3, 3, 3]
          and [b[3] for b in r73["boundaries"]] == [0, 1, 2, 3, 0, 1, 2, 3, 0]
          and r73["boundaries"][4][4] == ("C00", "C00", "C00")
          and r73["boundaries"][8][4] == ("C00", "C00", "C00")
          and r73["stray"] == 0)
    print("RESULT: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
