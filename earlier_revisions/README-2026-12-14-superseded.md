<p align="center">
  <img src="assets/logo.jpg" alt="Where Von Neumann Stopped, A Visit Flips the Cell — Stratum Research Group" width="720" />
</p>

# Where Von Neumann Stopped: A Visit Flips the Cell

A study of what a Langton ant can and cannot compute, and of the point where von Neumann's
own programme stopped.

---

## What this is

Langton's ant is a two-state turmite on the square grid: on a white cell turn right and
paint it black, on a black cell turn left and paint it white. Two rules, one ant, and from a
single black cell it builds a highway after about ten thousand steps and never stops.

This project asks two questions of that machine, and one of von Neumann's.

The first is whether an ant can compute. Gajardo, Moreira and Goles drew a small library of
gates in the ant's lattice (AND, NOT, Copy, Cross) and left it there. This work digitises
those drawings from the vector preprint, runs them, chains them, and finds out exactly how
far the chain goes before it stops. It goes further than expected and then stops at a wall
that turns out to be the mechanism itself: a visit flips the cell it reads, so a value
cannot be read without being consumed. From that, a ceiling.

The second is what happens when the ant is given more room: more colours, more ants, more
dimensions, and a spare layer. Each buys something and each is measured against its price.

The third is von Neumann's 29-state cellular automaton. His universal constructor is
described in prose and drawn as a block diagram, and the construction unit CU, the part that
would make it build, is named by Burks as the essential step remaining. This project
transcribes what the book does print, cell for cell, and reports where the paper stops.

## Scope

**In.**

- The drawn gate library of Gajardo, Moreira and Goles: digitised from the vector preprint,
  run on the real ant, chained, and closed as a computing machine.
- The read-once ceiling, its four closures, and the function class it leaves reachable.
- Multiple ants on one lattice: the shared cell, the carry ant, the role rules, the stray ant.
- Colour count: the cyclic negative for all k, the write-back read, the 2^N tree, the merge
  negative, dual rail, usable density.
- Higher dimensions: the exhaustive 3D census, the parity invariant and its contingency, the
  effective dimension, the d = 3 to 68 sweep, the stacked lattice, climbing rules.
- Von Neumann's 29-state automaton: a simulator validated against the book, three subtlety
  batteries, the figure-fidelity check, the organ inventory, the provenance ledger.
- The transient of the ant in finite material: clearance, cage, lag, and the certificate,
  which is the paper draft in this repository.

**Out, deliberately.**

- Any claim about all ant machines. The read-once theorem is proved for single-ant lattices
  and its scope is stated; the multi-ant work is not covered by it.
- Universality. The machine is not universal, and the ceiling is the result, not a gap to be
  filled later.
- Native addition. Closed three ways in note 04; no claim that a bigger lattice changes it.
- A 3D highway. There is none in the 576-rule census, and the sweep does not look for one.
- Any claim that the 29-state design was specified in full. The inventory counts what is
  printed, and the constructor is not printed.
- A literature survey. External work is cited where a number does load-bearing work, and
  labelled external where it is not ours.
- Physical implementation, or anything about ants other than these.

## The two halves, and the joint

The ant work carries the mechanism and the ceilings: what a gate costs, what a read costs,
what a second ant can carry, what a dimension buys, and where each of those stops.

The constructor work carries the history: what von Neumann actually printed, what can be
transcribed from it, and the exact point at which the paper runs out and design begins.

They meet on one observation, and it is the reason the title is what it is. In the highway
the read set is restored every period: the same 40 cells at the reference phase, all 40
load-bearing, and the board reproduced translated, period after period, indefinitely. In a
drawn gate one pass is enough to wreck the body: 50 of 123 AND cells changed, 30 of 38 for
NOT, 46 of 76 for Copy, and no restoring body exists in 227,898 legal walks per case over 28
register-and-heading cases.

So a visit flips the cell. In the highway the flip is the same flip every period and the
pattern returns. In a gate the flip is the computation, and the gate is spent. That is the
whole distance between the ant that builds a road forever and the ant that computes once.

## Status

Every claim in this repository carries one of four labels: **measured**, **proven**,
**bound**, **open**. The notes use those words and this README uses them the same way.

### Measured

- **The gate library.** AND computes on all four pairs, 124 / 124 / 132 / 224 steps. NOT, 76
  for a 0 and 48 for a 1. Copy copies: 00 → 00 in 108 steps, 11 → 11 in 144. Cross, 252 /
  900 / 1324 / 1860 steps, with both wires swapping sides.
- **The chain.** Drawn AND into the drawn un-mirrored NOT is NAND, one continuous ant, no
  hand-placed ant: 292 / 292 / 300 / 364 steps, decomposing exactly into AND, a 92-step
  48-cell corridor, and NOT.
- **The accumulator.** k = 2 to 6, 248 truth-table rows, every one a run of the real ant;
  the k = 6 machine is 3,551 cells and 6,454 steps and gets 128 of 128 rows.
- **The fold.** Six programs routed and run; 1,016 truth-table rows in total at seven and
  eight stages, routing holding to ten.
- **The column tape.** Four Copy gates, five registers, one continuous ant: 834 steps for a
  0 bit, 978 for a 1. The read is destructive and not cleanly, and the return pass cannot be
  made to work.
- **The carry ant.** Reads a register from outside the finished machine on all 8 rows for
  494 cells and about 500 steps, against 123 for the gate. Carries one bit, never both:
  0 of 40 register-heading pairs carry both.
- **Colours.** All 364 rules of the cyclic spaces for k = 2, 3, 4 run: not one keeps its
  route and its bit. The write-back read exists at three colours (6 of 1,728 rules, one
  canonical form).
- **Dimensions.** All 576 three-dimensional rules at 100,000 steps; 160 of them are secretly
  two dimensional; 24.3 per cent of the 4D sample fails to settle at 30,000 steps. The sweep
  is 13,200 rules, 200 per dimension, d = 3 to 68.
- **Von Neumann.** 13 of 13 validation runs, including Burks' own pulse table; 877 of 877
  battery cases with 8 deliberately wrong implementations all caught; Figure 12 transcribed
  and reproduced eight frames for eight.

### Proven

- **The parity invariant in 2D**: (x + y) mod 2 = heading mod 2 at every state, whatever the
  cell states are. Checked over 481,200 path states, zero violations.
- **The chaining rule**: a chain needs (xe − x1) + (ye − r) odd. It is a one-line test on any
  candidate gate.
- **The read-once theorem**: a value in a register pair is destroyed where it is read,
  because the ant flips every cell it visits. Single-ant lattices, scope stated.
- **The function class**: every read-once {AND, NAND} fold in the fixed input order, at most
  **2^(n−1) functions of n inputs**, which at four inputs is at most **8 of 65,536**. XOR,
  OR, parity, majority, addition and comparison are all out.
- **The 2^N floor**: a non-destructive N-bit read is an injection into (cell, heading)
  states, four headings per cell, so it needs at least 2^N / 4 cells, and a cell can fork a
  route but never merge one.
- **Three roles, three colours**: a wire, a turn-left cell and a turn-right cell cannot be
  built from two colours, by counting.
- **One generator, rank 2**: a single rotation moves a heading on a circle, so effective rank
  is at most 2; rank d comes from the d-cycle-with-a-sign, period 4d in every d from 3 to 100.
- **The highway's clearance**: the read set's extent normal to the drift is 10.000000 cells at
  every one of the 104 phases, so a highway cannot run in a corridor narrower than 10.0 cells.

### Bound

A bound is never a proof. Each of these carries its cap.

- **The collar**: no collared AND gate exists in bodies enumerated as self-avoiding walks in
  a 9 × 9 box up to length 18 (3,215 walks, 432 collar-compliant, 68 reaching both input
  registers, none computing conjunction). Walk-defined bodies, this interface, this box,
  length 18.
- **The five-position column tape**: three corridors found, no route for a fourth, inside the
  region that avoids the gates and corridors already placed.
- **A forward crossing over a consumed region**: 0 of 128 configurations, none in spot checks
  to 32 steps. If one exists it needs a longer trajectory.
- **A ramp from the drawn gate's exit pose**: from (28,5,0) heading east, up axis +z, the same
  pose for all four input rows, no ramp of four colour-2 cells or fewer reaches the spare
  layer. At most four cells, runs of at most 16 steps; a longer ramp is not excluded.
- **3D settling**: 0.7 per cent of 576 rules unsettled at a 30,000-step budget.
- **The infinite cloud**: no highway within four billion steps at density 0.5. Not "never".

### Open

- A right-to-left AND drawn to the rule (xe + ye − x1 odd). A design job with a one-line test.
- A sideways Copy: output port on its boundary, data path advancing in x.
- A collared gate drawn from scratch, beyond the bounded search.
- The Duplicate gate: three register strips visible in the drawing, gate not digitised.
- A fan-out gate as specified: two output pairs from one input pair, at least 22 apart.
- A re-readable tape cheaper than 2^N cells; and addressing memory without the tree.
- Five colours and above: sampled at 20,000 of 3,200,000 rules, so a rare rule is not
  excluded.
- The second cause of the pair-bank failure; a schedule that holds the complement without a
  tight margin; parking or refusing the stray ant.
- A ramp with a longer budget than four cells and 16 steps.
- Dimensions 69 to 100: the sweep stopped at 68 inside the compute window.
- The cause of the even-dimension deficit, which survives no permutation test as significant.
- The CU assembly; the constructing arm's advance and retreat transitions (Figs 45–50); the
  parametric organs (pulser first); the schematic organs; Fig 53, not opened.
- Time doubling: two formulations blow up; unfinished, and it gates any large run.
- The caption-only rows in the organ inventory, which will move the 4 / 7 / 5 counts when
  the pages are opened.

## What is in the repository

Directory names are the package names, so a directory can be traced to the run that made it.

```
paper/                         the paper draft, its simulator, its analysis and every run
  src/                         antx.c (ant.c plus --margin and --certat), antsim.c;
                               ant.c itself is in the version 2 archive
  analysis/                    the scripts, the JSON data, report_lag.txt, lag_campaign.sh
  out/                         every run, one JSON object per line, seed and command included
  paper/                       the markdown source, style.css, post.py, build_pdf.sh

notes/                         the five project notes and their index, 14 December 2026
  00-index.md                  read order, the load-bearing claims, the message id per project
  01-gates-and-computing-chain.md
  02-carry-ant-lattice.md
  03-higher-dimensions.md
  04-colour-count-and-reads.md
  05-von-neumann-constructor.md

langton-ant/                   the drawn library and what it does at its edges
  langton_right_to_left_gates/ mirrored NOT, the mirrored-OR negative, the two-row hand-off
  langton_cross_gate/cross/    Figure 7 digitised, the sideways-tape negatives
  langton_cross_gate/tape/     the four-Copy column tape, its steps and its consumption
  langton_climbing_rule_gates/ planar AND and NOT under a roll-clock rule, and the chain
                               that does not join them
  langton_second_ant_wander/   where a deflected second ant goes

carry-ant-lattice/             the machine, and multiple ants on one lattice
  antmachine_accumulator/      the k-stage accumulator, the chain check, the obstruction
  fanout-fold/                 the programmable fold, the six programs
  multiant-roles/              disjoint ants, the shared cell, the rendezvous, the rule set
  multiant_collar/, multiant_collared_and_search/, multiant_carry_inversion_addendum/
  pair-read/                   two ants per register
  approach-dualbank/           the approach cell, dual rail, the pair bank
  carry_ant_lattice/stack/     the 3D stacked lattice machine

colour-work/
  colour_three_lattice/        the three-colour mixed lattice: gates, ramp, obstruction, machine

dimension-sweep/
  langton_dimension_sweep/langton_hd/   the 3D census, the invariant, the 4D battery
  sink_trap/                            the d = 3 to 68 sweep, spectra, families

von-neumann-constructor/
  stage-one/                   vn29.py, validate.py, validate2.py, validation-output.txt
  vn29_subtlety_batteries/     the three batteries and the mutation matrix
  vn29_stage2_fidelity_result/, organ-inventory/, organ-drawings-addendum/
  vn29_stage2_latest/          the first organ in the parts bin, and ledger.md
  ledger.md                    the provenance table, one row per organ
```

## Reproducing the headline numbers

Every run is deterministic in its seed, and each JSONL line records the command line that
produced it. Nothing here needs a GPU, and no single step is long: the paper's whole
programme is about six minutes of one core for version 2's 2,220 runs, fifteen for the
clearance sweep, twenty-five for the lag and certificate studies, and nothing for version 3's
campaign because it was run inside a wall-clock budget and its runs are committed.

**The paper.**

```
cd paper/src && gcc -O2 -o antx antx.c -lm && gcc -O2 -o antsim antsim.c -lm

# from paper/
python3 analysis/analyze_lag.py     # every lag number in section 9; writes report_lag.txt
python3 analysis/analyze2.py        # the corridor tables of section 6.3
python3 analysis/fit_limit.py       # the limit of the threshold
python3 analysis/footprint.py       # the 40-cell read set
python3 analysis/perturb2.py        # the flip test
python3 analysis/band.py            # the must-be-white split
python3 analysis/verify_orbit.py    # section 6.1 on a second implementation: all 104 phases
python3 analysis/finalize.py        # refills the paper's numbers from lag_v3.json

sh paper/build_pdf.sh <md> <pdf>    # the draft and its PDF
```

**The gates and the tape.**

```
cd langton-ant/langton_right_to_left_gates && python3 gates.py
python3 sweep.py                    # all 16 symmetry variants of both gates
python3 handoff.py                  # the two-row register hand-off
python3 search3.py 1 95 20          # the corridor search that found nothing

cd langton-ant/langton_cross_gate/cross && python3 fig7_extract.py
python3 cross.py && python3 sideways.py && python3 chain_cross.py && python3 analysis_layout.py

cd langton-ant/langton_cross_gate/tape && python3 tape.py && python3 measure.py

cd langton-ant/langton_climbing_rule_gates && python3 s3_gates.py
python3 s4_machine.py && python3 s5_design.py

cd langton-ant/langton_second_ant_wander && python3 second_ant_wander.py
```

**The machine and the multi-ant work.**

```
cd carry-ant-lattice/antmachine_accumulator/antmachine && ./run_all.sh
    # chain.log is the 292/292/300/364 NAND check; machine_k2..6.log are the accumulator table
cd carry-ant-lattice/fanout-fold/antmachine && ./run_all.sh && python3 program.py
cd carry-ant-lattice/multiant-roles && ./run_all.sh
cd carry-ant-lattice/pair-read && ./run_all.sh
cd carry-ant-lattice/approach-dualbank && ./run_all.sh
cd carry-ant-lattice/carry_ant_lattice/stack && ./run_all.sh
```

**Colours and dimensions.**

```
cd colour-work/colour_three_lattice && python3 s6_three.py && python3 s7_ramp.py
python3 s8_obstruction.py && python3 s9c_machine.py

cd dimension-sweep/langton_dimension_sweep/langton_hd && ./run_all.sh    # about three minutes
./run_all.sh 1                      # 2D validation and the 3D census only

cd dimension-sweep/sink_trap && ./run_all.sh sweep    # resumes; skips dimensions on disk
```

**The constructor.**

```
cd von-neumann-constructor/stage-one && python3 validate.py && python3 validate2.py
cd von-neumann-constructor/vn29_subtlety_batteries && python3 battery1_growth.py
python3 battery2_oneway.py && python3 battery3_kill.py && python3 mutation_matrix.py
cd von-neumann-constructor/vn29_stage2_latest && python3 fig12.py
python3 measure.py && python3 arm.py
```

**What does not reproduce from this repository.** Said plainly, because a command that does
not work is worse than a missing one.

- The 33,620,498 configurations and the 233,232 maximum in section 10 of the paper are the
  external repository's, not ours: `evanmack45/langtons-ant-highway`, created 19 September
  2026, an unpublished project made by an AI in one session. It is not vendored here and its
  enumeration is not re-run here. The paper must label those numbers as external; the 14
  December recheck lists that as an open fix (F9).
- Dimensions 69 to 100 were not run. The sweep stopped at 68 inside the compute window;
  `./run_all.sh sweep` resumes from the files on disk.
- Version 1's 160-of-160 replication rests on version 1's report. Re-running the replica
  would settle it; nothing in the later work touches it.
- The certificate recounts in section 9.4 were not re-run for the 14 December recheck.
- Time doubling is unfinished. The 4.1-year figure for a constructor-sized machine is an
  upper bound on this implementation, not a verdict on the machine.
- The version 1 and version 2 archives, the battery archive, the clearance archive and the
  lag/certificate archive are referenced by section 16 and are not all in this repository
  yet. Where a number comes only from one of them, its script is named above and the archive
  it lives in is named in the paper.
- 40 of the scripts import from an absolute path on the machine that produced them
  (`/downloads/work/...`). Change that one line before running them anywhere else.

## Claim discipline

This is the rule for anyone reading or extending the work.

1. **Every claim is marked measured, proven, bound or open.** Measured means a number
   produced by running the real thing. Proven means an argument from the rule or from
   counting, not a search. Bound means a negative limited by a stated cap, box or sample.
   Open means unresolved.
2. **A bound is never a proof.** The collar search, the five-position tape, the forward
   crossing and the ramp are all bounds, and they say so where they are stated.
3. **Every number that depends on a cap, a sample or a box carries it beside the number.**
   200 rules per dimension; 9 × 9 box to length 18; 40 register-heading pairs; 128
   configurations; 14 trials; 1,188 entry cells; 877 battery cases; 5,340 corridor runs and
   1,260 controls; 841, 387 and 50 lag runs at k = 4096, 8192 and 16384.
4. **Where a claim was refuted, the refutation is published, not deleted.** Section 4 of each
   note, and the corrections log below.
5. **A measured maximum is not a maximum.** Where a space is sampled, the sample is stated and
   what it can and cannot say about the maximum is stated with it.

## Corrections log

Every claim below was made and then refuted. It is here because a project that hides its
retractions is worth less than its retractions.

### The drawn library (note 01)

| Claim | What replaced it |
|---|---|
| "Nobody has ever run the circuit construction." (13 Dec) | The failure was our transcription, not a gap in the paper: the input-2 bit sat on column 13 while the register box is drawn over 16 and 17, and the dashed gap below the gate was read as a lattice break when it is a drawing break. The construction runs: AND on all four cases. The real gap is the right-to-left gate that Section 2 says must be constructed and no figure shows. |
| "The Copy gate does not copy." | It does. The extraction had kept the drawing's dashed break as a lattice row; closed up, 00 → 00 in 108 steps and 11 → 11 in 144. The pitch numbers in that addendum were also wrong (5.52 was a median over adjacent line gaps, applied to the wrong axes); the figures are drawn at different scales and no single pitch serves both. |
| "The two-row NAND is a continuous ant from one row to the next." | That run started row 2 by hand at (19,27) west, and that state is impossible. The register hand-off is real; a continuous ant between those two rows cannot exist, and the parity rule is why. |
| "The corridor is one gadget short." | The target was never an ant state: 11,727 corridor configurations, not one odd arrival. |
| "A drawn gate body is shaped so the walk restores it." | One traversal leaves 50 of 123 AND cells changed, 30 of 38 for NOT, 46 of 76 for Copy. A search of 227,898 legal walks per case over 28 cases found no small restoring body. The library has no restoring structure at all. |
| "Fan-out is missing." | Fan-out is impossible in this geometry, closed four ways: one consumer per register (18-cell minimum overlap), no lattice hosts both producers of one gate's inputs (35 cells minimum disagreement), no gate writes two registers from one input, and no drawn gate can be collared without being destroyed. |

### Multiple ants (note 02)

| Claim | What replaced it |
|---|---|
| "The role junction needs no body." | The junction cell flips, so the role alternates unless a body restores it: two cells, each visited twice, four body visits per traversal. |
| "The ant-count factor's zero variance is a result." | It is an artifact of the harness, and the toolkit now says so. |
| "The earlier register census was complete." | It never asked whether a heading is an arrival heading at all. 26 of 68 register-and-heading pairs are; the other 42 have the approach cell inside a gate body. |
| "Two ants on one register give a carrier for both values." | 0 of 36 configurations give exactly one escape, 0 of 512 over the four-cell geometry. The pair read identifies the value by counting carriers, delivers the escaping value twice in both polarities, and delivers nothing for the other. |
| "A two-cell approach body can be made to survive a traversal." | The path is not ant-legal: A B A needs a reversal, and only quarter turns are allowed. |

### Colour count (note 04)

| Claim | What replaced it |
|---|---|
| "A single visit reads a bit without destroying it, so a tape can be read repeatedly." | The destructive read is a property of the flip, not of the colour count. In the cyclic space the route never repeats at any k (364 rules, and the k-colour argument holds for any k). Where a cell may write back, the read exists at three colours, but it is a mark plus a restore, and a re-readable N-bit tape then costs 2^N cells: 3, 12, 37, 102, 263, 648 for N = 1 to 6. |
| "The mark makes the tape self-describing, so it can be restored in place." | The restore pass cannot retrace: on an eight-cell row pass 1 marked all eight and touched 33 cells, pass 2 visited 33 and touched 1, and consumption went from 32 cells to 63. |
| "Three colours are enough for a mark/restore pair on both bit values." | It needs four: 512 of 65,536 rules. Three colours have none. |
| "A merge cell can be set by the branch that arrives at it." | No cell at k = 2, 3, 4 sends two different entry headings to the same exit and is left in the same colour for both, because a turn permutes the four headings. The corridor reads 2 of 2^N tapes; the saving is in cells, not in reads. |
| "More colours buy more usable capacity." | Usable density is 0.0, 1.0 and 1.585 bits per cell for k = 2, 3, 4 and stays at 1.585 for 5 and 6. It saturates at four colours. |

### Higher dimensions (note 03)

| Claim | What replaced it |
|---|---|
| "A spare layer makes destruction non-fatal." | A second pass along the consumed wire fails; on the spare layer it reproduces the first pass exactly, after the low lane is spent. But a forward crossing over a region already consumed works in 0 of 128 configurations, and the spare layer does not lift the drawn gates: exactly one of 576 3D rules reproduces the drawn AND and it never leaves its plane. A spare layer changes where a later stage can sit, for three cells per crossing. It does not make a consumed region reusable forward. |
| "5D and above will do better than 4D." | The trend is monotone down: 1.000 at d = 3 to 0.52 at d = 68, and it never rises above 4D. |
| "The even-dimension deficit is established." | It is real at d = 4, 6 and 8, each below both odd neighbours with disjoint 95 per cent intervals, but it does not carry across the sweep: even 0.602 against odd 0.648, a 4.7 point gap, permutation p = 0.073, and the period-2 spectral component fails its own test at p = 0.136. It survives only inside the full-rank rules. Do not build on it. |
| "An isoclinic single generator reaches full rank." | A single rotation moves a heading on a circle, so a single generator has effective rank at most 2; the isoclinic 90° generator is rank 2 and confines the ant to the plane of the pair it swaps, period 8 in all 49 even dimensions. Rank d comes from the d-cycle-with-a-sign, period 4d in every d from 3 to 100, in odd d as well. |
| "The 3D rule named in the brief is genuinely three dimensional." | It is a two-dimensional ant: heading span rank 2, extent in 2 axes, period 104, onset 9,977. 160 of the 576 3D rules are secretly lower dimensional in the same way. |
| "Parity is universal." | It is universal in 2D, contingent above: 213 of 576 in 3D (37 per cent), 215 of 400 sampled in 4D (54 per cent), and none of the 320 rules containing a 120° rotation has it. |

### The constructor (note 05)

| Claim | What replaced it |
|---|---|
| "The organs are all drawn cell for cell." | Four are drawn cell for cell and can be typed in as printed; seven are cell-level schemas over parameters (k and u not fixed by the figure); five are organ-level schematics with no cells at all; the constructor itself is a block diagram. The boundary runs through the organs, not between the organs and the constructor. |
| "Figures 39 and 41 are each one drawing split across page fragments and must be stitched cell for cell." | Neither contains a single cell, so there is nothing to stitch: 39(a) is a schematic with sub-blocks and decimal delays, 41(a) is boxes CO-1 to CO-4 with port labels. |
| "The stage-two run is a compute problem." | It is not a compute problem first. There is no configuration to run: the cell-level layout of CU does not exist in the book. The 4.1 years is an upper bound on this implementation, offered as a bound. |

### The paper (14 December recheck, F1–F11)

| Claim | What replaced it |
|---|---|
| Version 1's exponent 2.27 was a property of the ant (and was "held constant" by an invariance test at fixed k = 48). | 2.27 was one point on a falling curve: clouds of half-width 32, 64 and 96 sit at 2.758, 2.309 and about 2.3. Version 1's invariance test varied size over only a factor of 2.5 and could not see the fall. |
| The lag fractions are 0.275, 0.269, 0.200 at k = 4096, 8192, 16384, against q90 of 6.7, 19.6 and 4.5 million. | 0.263, 0.274 and 0.280 (221 of 841, 106 of 387, 14 of 50), against q90 of 6.6, 20.7 and 3.7 million. The section 15 numbers and the abstract's 19.6 million were from an earlier sample. |
| "The additive form fits five medians within 10 per cent." | True of version 1's fit on k = 384 to 2048 (ratios 0.92 to 1.06). Refitted on k = 512 to 4096 it keeps r² 0.994 but misses by 39 and 23 per cent at k = 512 and 768. |
| k = 4096 has one median onset. | It has two, 7 per cent apart: 12,121,512 on the size study's 120 runs, 13,011,336 on the lag campaign's 841. The refit on the larger sample gives a = 0.7565, L = 431,920, r² 0.9971, and predictions of 51,201,105 at k = 8192 (ratio 0.979) and 203,508,662 at k = 16384 (ratio 0.811). Section 15 should use the range. |
| "The one-black-cell case is proved." | Proved up to three native-compiler checks: no sorry and no explicit axioms, but three finite checks run through Lean's native compiler rather than the kernel, and our own build hit its time limit before the final axiom check. |
| Section 12 accounts for every claim of versions 1 and 2. | Three were missing: the 46 black cells per period (superseded by an exact count, 40 distinct cells at the reference phase, 38 to 53 across phases, median 44, 46 counted with repeats); the 4,900 configurations at 15 of 22 phases (confirmed and restored); and the lag saturation claim (restated as the mixing weight, not withdrawn). |
| "3.9 million apart" for the gap between the median onset and the median first exit at k = 4096. | 3.7 million: 13,011,336 against 9,349,873. |
| "The flat segment is 1.959 to 2.082 over six sizes." | Over eight sizes, k = 128 to 4096. |
| "At a cost of 0 minutes of one core." | A placeholder; removed. A table header inside a paragraph, so the table did not render; fixed. |
| Section 10's "an exhaustive enumeration of 33.6 million configurations found a maximum of 233,232" without a label. | Must read as the external, unpublished September repository's result, not reproduced here. Section 3 labels it; section 10 does not. |

## Provenance: what is von Neumann's and what is ours

One row per organ, from `von-neumann-constructor/ledger.md`. **HIS** means transcribed from a
drawing the book prints. **OURS** means designed from prose, because the book gives sub-blocks
and delays rather than cells.

| Organ | Figures | Class | Seen | Provenance |
|---|---|---|---|---|
| Direct-process configuration | 12 | fixed, cell for cell | 600 dpi | HIS: transcribed and validated, eight frames for eight |
| Constructing arm head | 44(b), 44(c) | fixed, cell for cell | 600 dpi | HIS: transcribed, quiescent 40 steps, no drift |
| Constructing arm head | 44(a) | fixed | 600 dpi, unread | HIS: **not transcribed**; the label overlaps the cell |
| Constructing arm advance and retreat | 45–50 | fixed | no | HIS: pending full-width crops and port stimuli |
| Crossing organ | 42 | fixed, cell for cell | no | HIS: pending |
| State organ SO | 43 | fixed, cell for cell | no | HIS: pending |
| Pulser | 15, 16 | parametric | 600 dpi | HIS: k and u to be chosen and recorded |
| Periodic pulsers | 17–20 | parametric | no | HIS |
| Decoder D | 21, 22 | parametric | no | HIS |
| Triple-return counter | 23, 24 | parametric | no | HIS |
| 1 vs 10101 discriminator | 25 | parametric | no | HIS |
| Recognizer R | 26 | parametric | no | HIS |
| Coded channel | 27–30 | parametric | no | HIS |
| Static-dynamic converter | 53 | unclassified | no | HIS: not opened |
| Tape unit MC + L | 31–37 | schematic, no cells | no | OURS |
| RWE | 39 | schematic, no cells | yes | OURS |
| Control organ CO | 40 | schematic, no cells | no | OURS |
| RWEC | 41 | schematic, no cells | yes | OURS |
| Construction unit CU | 50, 54–56, and the Section 5.2 prose | block diagram | yes | OURS: entirely design |

Two rows carry their own note. **44(a) is recorded as unread, not transcribed**: the label
and the special-element stroke overlap the cell at 600 dpi, and it would be easy to fill in
from 44(c). It was not filled in, because a guessed cell in a parts bin is worse than a
visible gap. And **the five schematic organs and CU are marked OURS** as a consequence of
the inventory, not as a claim of originality: their figures give sub-blocks and delays, so
any cell-level version is a design decision that has to be recorded and defended as one.

The control unit is the part of the constructor that is entirely ours: behaviour specified in
Section 5.2 as a coordinate system, a secondary automaton on a rectangle of width a and
height b at (x1, y1), and the arm's operations as sequences of stimuli. Burks, p. 271: *"Thus
the essential step remaining in von Neumann's program ... is to design the construction unit
CU."* That sentence is where the title comes from.

## Running it

- **Python 3** with `numpy` and `scipy` for the batteries and the dimension work, and
  `matplotlib` for the sweep's plot. `vn29.py` is standard library only, no dependencies.
- **A C compiler** for the paper's simulator: `gcc -O2 -o antx antx.c -lm`.
- Every run is deterministic and seeded: 20261214 throughout, and per-dimension seeds
  `default_rng([20261214, d])` in the sweep.
- Run each package from its own directory. 40 of the scripts import from an absolute path on
  the machine that produced them; change that one line before running them elsewhere.

## Licence

<!-- Not chosen yet, and left as a question rather than a default.

     Nick is an open access advocate and will have a view. The two halves pull differently:
     the text wants a content licence, the code wants a software one.

     Options as they stand:
       text  CC BY 4.0
       code  MIT
       both  CC BY 4.0, if one licence for the whole repository matters more than
             permissive reuse of the scripts

     Decide before the repository is published, and say which files each licence covers. -->

## How to cite

```
@misc{mynhardt2026vonneumann,
  author = {Mynhardt, Nick},
  title  = {Where Von Neumann Stopped: A Visit Flips the Cell},
  year   = {2026},
  note   = {Preprint and code. Paper draft version 3, 13 December 2026;
            project notes, 14 December 2026.}
}
```

Add the repository URL to the note field when it is published. If you cite one result rather
than the project, cite the note that owns it: the read-once ceiling is note 01, section 1.9;
the clearance bound is section 6 of the paper; the construction unit's absence is note 05,
section 1.4.

---

*The paper draft in this repository is version 3, dated 13 December 2026, and its front
matter still reads "Where the ant builds its road". The 14 December recheck (F1–F11)
supersedes parts of that text; where the two disagree, the recheck is right. The five project
notes are dated 14 December 2026 and are the record this README follows.*
