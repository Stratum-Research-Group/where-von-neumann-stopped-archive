"""Two PP(1) blocks in series: does block1's b start block2?

Block1 is pp20f's transcription at columns 0-12. Block2 is the same block shifted to
columns 18-30. Block1's b cell is at (2,13); a line of ordinary right-pointing cells runs
(2,14), (2,15), (2,16), and block2's a+ input cell is at (2,17).

Question for gate 1: does a pulse leave block1 and reach block2's start, and when.
"""
import sys
sys.path.insert(0, "/downloads/vn/code")
from vn29 import *
R, UP, L, DN = 0, 1, 2, 3
o, dn, up = T(0,R,0), T(0,DN,0), T(0,UP,0)
spd = T(1,DN,0); CQ = C(0,0)
ROW1 = [o, o, CQ, o, CQ, o, CQ, o, CQ, o, CQ, o, CQ]
ROW2 = [U, U, o, o, o, o, o, o, o, o, o, up, spd]
ROW3 = [dn, o, o, o, o, o, o, o, o, o, o, dn, CQ]
ROW4 = [o, CQ, o, CQ, o, CQ, o, CQ, o, CQ, U, o, up]
def block(c0):
    c = {}
    for r, row in enumerate((ROW1, ROW2, ROW3, ROW4)):
        for k, s in enumerate(row):
            if s != U: c[(r, c0 + k)] = s
    c[(2, c0 + 13)] = o          # b, pointing away from G3
    return c
def excited(s): return (is_T(s) and t_parts(s)[2] == 1) or (is_C(s) and c_parts(s)[0] == 1)

B1, B2 = 0, 18
cells = {}
cells.update(block(B1)); cells.update(block(B2))
for col in (14, 15, 16, 17):     # the wire from block1's b to block2's a+
    cells[(2, col)] = o
def main(steps=200, start_at=0):
    g = Grid(dict(cells))
    b1, b2, wire = [], [], []
    for t in range(steps):
        g.set(2, -1, T(0,R,1) if t == start_at else T(0,R,0))    # block1 a+
        g.set(0, -1, T(0,R,0))                                   # block1 a- idle
        b1.append(excited(g.get(2, B1+13)))
        b2.append(excited(g.get(2, B2+13)))
        wire.append(excited(g.get(2, 17)))
        g.step()
    def first(x): return next((i for i,v in enumerate(x) if v), None)
    def ones(x): return [i for i,v in enumerate(x) if v]
    print("block1 b first at t+%s, %d pulses in %d steps" % (first(b1), len(ones(b1)), steps))
    print("wire at (2,17) first at t+%s, %d steps excited" % (first(wire), len(ones(wire))))
    print("block2 b first at t+%s, %d pulses in %d steps" % (first(b2), len(ones(b2)), steps))
    if ones(b1): print("block1 b gaps: %s" % sorted(set(b-a for a,b in zip(ones(b1),ones(b1)[1:]))))
    if ones(b2): print("block2 b gaps: %s" % sorted(set(b-a for a,b in zip(ones(b2),ones(b2)[1:]))))
    print()
    print("block1 b: %s" % "".join("1" if x else "0" for x in b1[:90]))
    print("block2 b: %s" % "".join("1" if x else "0" for x in b2[:90]))
if __name__ == "__main__":
    main()
