# Clock geometry closed, 2026-12-15 12:00

Assembled 12:00 SAST, 15 December 2026. This hour the clock geometry closed, so this zip is
the record of that answer, the two states it replaced, the construction rules that came out of
it, and the four run packages used to check it.

## The final geometry

- Clock 26 wide by 4 high, gate column 15.
- Confluent pinned at column 14, loop extending left to column -11.
- Perimeter 56, period 57.
- Requirement 47. Margin 10 cells.
- d pulses at 39, 96, 153, 210, 267, gaps of 57.

This is section V of `routing_design.txt`, and it is reproduced independently: run
`python3 clocksize2.py 26 4 15` from the `clocksize/` folder in this zip and it prints
perimeter 56, period 57, d pulses [39, 96, 153, 210, 267, 324, 381], gaps [57], needs 47,
margin 10, RESULT: PASS, exit 0. I ran that command while building this zip and got exactly
those numbers. The gate column must be given as the third argument: the script defaults it to
`max(20, w+5)`, which for 26x4 would be 31, and that is not the geometry being built.

## The two withdrawn states, and why they were withdrawn

1. **The mirrored loop.** Written out explicitly with the confluent at the top-left corner, the
   loop came out 33 cells long against a perimeter of 34. One corner was never added, so the
   loop was open and the clock gave zero output. One cell missing from a closed loop is not a
   loop.
2. **34x4, perimeter 73, gate column 39.** The margin was checked against a return length of 25,
   which is the value hardcoded for gate column 20 and its own return path. At gate column 39
   the real return length is 47, so the requirement was 95 against a period of 73.
3. **44x4, perimeter 93, gate column 49.** The same error again: the real return length there
   is 57, so the requirement was 115 against 93.

Both withdrawn clock sizes failed for one reason, not two: a return length measured in one
geometry was reused in another. They are recorded here so nobody rebuilds them.

## Three construction rules, his

**The switch inequality, his.** At a return length of 57, a 15x14 clock (perimeter 55) gives d
pulses [33, 88], two pulses. 15x15 (perimeter 57) gives [33], one pulse, a- arrivals [61], and
G3 stays C00. One unit of period flips it. So "perimeter at or above the return length" is a
hard boundary with no slack, and a clearance of exactly zero is a boundary to protect, not a
pass to record.

**The slope cancellation equation, his.** With perimeter = 2w + 2h - 3 and requirement =
2*gate column + 17, setting delta = gate column - w gives:

    perimeter - requirement = 2h - 2*delta - 20

The width term cancels identically, so no width ever closes the gap and growing the clock
sideways was the wrong direction. At h = 4 that is margin = -2*delta - 12: delta of -7 clears
by 2, and each further unit the gate sits left of the loop's right edge buys two cells of
margin. This is the design equation now.

**The guard band, his.** Keep row -1 and row 4 empty above and below every PP(1) block, and
route returns on row -2 or on row 5 and beyond. An excited confluent emits into every
orthogonally adjacent transmission cell that does not point at it, so a return wire on row -1
makes the row 0 confluents fire upward into it during a stop, and that feedback storm corrupts
G3 to S_11. With the band, a- receives the single pulse [61] and G3 stays C00. This is the
mechanical reason Figure 24 draws hatched unexcitable bands, so the figure was right.

## The two placement locks

Both were found by measurement, and both silently produce zero output.

- Gate column 11 puts the gate on the block's own row -2 cells, which occupy columns 0 to 13,
  and gives 0 d pulses. So gate column 14 or more.
- Gate column 14 with w = 25 puts the up-column on the loop's own right edge, which is the
  confluent, and again gives 0 d pulses. So gate column 15 or more.

With delta of -11 and a gate column of at least 15, the smallest workable width is 26.

## The standing rule, from three consecutive failures

**A number measured in one geometry is not valid in another.**

Return length has to be derived from the routed path every time, and any report that quotes a
margin has to say where the number came from. The three instances: the mirrored loop's 33 cells
measured against a 34 perimeter; the return length of 25 hardcoded for gate column 20 reused at
gate column 39; the same reuse again on 44x4.

## What is still open, and this one matters

- The margin of 10 is **derived, not measured**. The requirement of 47 uses a return length of
  23, from the intended return path from d along row -2 to a- at (0,-1). That wire is not
  built. The margin check has to be repeated once it exists, and if the measured return length
  comes out larger than 23, raise delta rather than w.
- No chain cells have been placed. Nothing is chained yet.

## Onset: a correction to the record

The 09:10 status saying the five-colour sweep was running was wrong. Nothing executed between
09:07 and 11:59, so only the k = 1 group exists, committed at 08:53. The sweep was restarted as
all 32 rules at a 1M draw cap in a single run, then 5M on the rules that show anything.

## The clocksize package, and how it was checked

`clocksize/` was verified clean on all four commands, with zero differences and exit 0, and he
ran it himself. The four commands and their expected output are in `clocksize/README-run.txt`:

    python3 clocksize.py 15 4         perimeter 34, period 35, d pulses [33, 68, 103, 138, ...]
    python3 clocksize.py 25 4         perimeter 54, period 55, d pulses [43, 98, 153, ...]
    python3 clocksize.py 8 4          perimeter 20, period 21, d pulses [33, 54, 75, 96, ...]
    python3 clocksize.py --boundary   stop at 109 gives 3 pulses, stop at 110 gives 4

## What is in this zip

| file or folder | what it is | source | sent or modified |
| --- | --- | --- | --- |
| `README.md` | this file | written here | 2026-12-15 12:07 |
| `routing_design.txt` | the design document, 987 lines, revision 5, section V is the closed geometry | forwarded by main, originally the 11:59 revision | 2026-12-15 11:59 |
| `clocksize2.py` | the script that builds 26x4 at gate column 15 with the confluent pinned at gate column minus one | forwarded by main | 2026-12-15 |
| `clocksize/clocksize2.py` | the same script, placed next to the modules it imports so it runs | copy | 2026-12-15 |
| `latch/` | latch test, the guard band check | message 1a278f30e7fe77dd | 2026-12-15 11:05 |
| `retime/` | retiming test, the period must come from the clock and not the gate | message 1a27906c0f1899b0 | 2026-12-15 11:26 |
| `clocksize/` | clock size and the turn-off boundary | message 1a279199fb3775a6 | 2026-12-15 11:47 |

Each package folder holds `README-run.txt`, its own script, and the shared `vn29.py` and
`pp1.py`. The three `.zip` files in the root are byte-identical copies of what arrived, so the
packages are here twice: runnable and as delivered.

`clocksize2.py` imports `vn29` and `pp1`, so run it from a folder that holds both:

    cd clocksize && python3 clocksize2.py 26 4 15

`SHA256SUMS.txt` covers every file in this zip, and `FILELIST.txt` lists them with sizes.

## Left out, and why

- **The rest of the archive.** This hour was asked for as one zip and one README, so this zip
  is the clock geometry and its packages only. The paper, counter sources, provenance audit and
  email index are unchanged since the 10:00 archive and still sit on the 10:00 messages.
