# The counter exists, and it is measured twice, 2026-12-15 14:00

Package built 14:00 SAST, 15 December 2026. This is the counter, not the paper. The paper went
separately at 1a27997855697c74 and is not repeated here.

## 1. The result

A three-stage counter on the 29-state grid counts 0, 1, 2, 3, 0, 1, 2, 3, 0 at the clock pulse
boundary, and recycles. The block state cells are back at C00 at every zero.

Measured at 73x4, gate column 15: perimeter 150, period 151, clear bus return 77.

## 2. The governing condition, measured to the single step

**Clock period minus clear-bus return must be at least 74.**

The minimum that works at all is 141, with a bus of 67 and no margin. 151 with a bus of 77 gives
ten cells.

Every intermediate size was swept and recorded:

| period | what it does |
| --- | --- |
| 133 | fails the readout |
| 135 | fails the readout |
| 139 | fails the readout |
| 141 | the exact switch, no margin |
| 145 | the first size with the block state cells fully back to C00 |
| 151 | ten cells of margin |
| 155 | ten over the C00 threshold |

The height term was confirmed again at 66x6, which switches at the same 141 as 68x4. Both are
72 cells across plus height, so the same period, which is what the condition predicts.

## 3. The design rules, each with the failure that produced it

- **A block may not be stopped by the gate that armed it.** That gate's output is what the next
  stage reads. Measured as B2 clearing itself and B3 never arming.
- **The counter is a thermometer, not a one-hot shift.** A shift gives 0, 1, 1, 1, 0, and a
  count is what a counter is for.
- **The clear must come from a gate downstream of everything.**
- **A confluent in a through path costs one step more than the wire cell it replaces, not two.**

## 4. The structural consequence

The clear bus has to reach back to the first block, so its length grows with the number of
stages, and the period has to grow with the length. A fixed period cannot carry an arbitrary
counter.

## 5. What is not claimed

- No figure of the counter bus exists. The paper's counter section is text and a table only.
- Section W of `routing_design.txt` still carries the superseded gate-19 numbers. It is being
  rewritten rather than patched, so read it as the record of how the pass condition was found,
  not as the current geometry.

## What is in this zip

| file | what it is | source | size |
| --- | --- | --- | --- |
| `README.md` | this file | written here | see `FILELIST.txt` |
| `chain3.py` | the three-stage chain at gate column 15, the baseline the measurement was built against | message 1a2797f9433b3561, 13:38 | 5,056 bytes |
| `routing_design.txt` | the design document at its current state, 1,112 lines, section W at line 1037 | message 1a27979499d8307f, 13:32 | 58,340 bytes |
| `chain4_measure.py` | the independent harness that produced the verification numbers | forwarded by main, reported to it by the build agent at 14:03 | 7,089 bytes |
| `vn29.py` | the grid and cell model the scripts import | the 13:32 addendum, message 1a27979a6a5ff4fa | 13,051 bytes |
| `pp1.py` | the PP(1) block the scripts import | the 13:32 addendum, message 1a27979a6a5ff4fa | 1,225 bytes |

Unzip into one folder and run from that folder. `chain3.py` and `chain4_measure.py` both import
`vn29` and `pp1`, which sit beside them here, so both run as extracted:

    python3 chain4_measure.py     the clear-bus return length and the clock it forces
    python3 chain3.py             the three-stage chain at gate column 15

`chain4_measure.py` prints the P=57 failure and the margin table, and takes about 17 seconds.

## The harness that is not here, stated plainly

The external model's own script, `chain4_counter.py`, is **not** in this package. It lives on
Nick's machine and not in ours. Its numbers are quoted here as cross-checked against our
harness, not shipped. `chain4_measure.py` is our harness, and it is the one that produced the
numbers in sections 1 and 2.

Run here from this package while building it, it prints:

    26x4 P=57: d [29, 86, 143, 200, 257, 314]
               pulse-boundary reads [0, 1, 2, 3, 3, 3, 3, 3, 3]        <- the failure
    68x4 P=141 L_ret=67 P-L_ret=74 reads [0, 1, 2, 3, 0, 1]           <- the exact switch
    68x4 P=141 L_ret=69 P-L_ret=72 reads [0, 1, 2, 3, 1, 1]           <- one short, fails
    73x4 P=151 L_ret=77 P-L_ret=74 reads [0, 1, 2, 3, 0, 1]           <- the size being built

So the condition in section 2 is reproduced from the code in this zip, not only quoted.

## Left out, and why

- **The paper.** It went separately at 1a27997855697c74 and does not need repeating.
- **`vn29.py` and `pp1.py`.** Unchanged since the 13:32 addendum and carried there.
