<p align="center">
  <img src="assets/logo.jpg" alt="Where Von Neumann Stopped, A Visit Flips the Cell — Stratum Research Group" width="720" />
</p>

## Contents

- 1 Cells, quiescence, update
- 2 Transmission states, ordinary and special, and why they exist
- 3 The growth rule: nine cases, confirmed twice
- 4 Colour count, and what a read costs
- 5 Dimension
- 6 What the substrate will not do
- 7 The rule, the ant, and the conventions
- 8 The drawn library
- 9 Chaining: the parity invariant, and the chain that computes
- 10 The column tape
- 11 The Cross gate, and the sideways tape that does not exist
- 12 The accumulator
- 13 The programmable fold
- 14 The ceiling
- 15 Many ants
- 16 The machine lifted: three dimensions
- 17 What a tape has to do
- 18 Encoding and reading
- 19 The destructive read, in tape terms
- 20 The highway as the one self-restoring tape
- 21 What the road needs, and what a visit costs it
- 22 The 29-state machine
- 23 The organ inventory, and the layer table
- 24 The arm, as printed and as reproduced
- 25 The construction algorithm, printed in full
- 26 What the construction unit must do, and what is missing
- 27 The dataset and its family
- 28 The distribution, and the prelude that is real and useless
- 29 The slope wave, and the infinite cloud
- 30 The extra battery, and what broke
- 31 The bounded active core is false
- 32 The lag, the threshold sweep, and the certificate's rate
- 33 Yesterday's findings under today's conditions
- 34 Open problems
- 35 Corrections
- 36 Reproduction, and the record




## What this is

This paper is about a square grid of cells with a finite alphabet, and about automata that
move on it by reading a cell, writing it and stepping. Two instances are used throughout.
Langton's ant has two cell states and a single walker that carries its own state. von
Neumann's 29-state automaton has no walker: state travels as pulses through cells built to
pass them.

The paper has five parts.

Part I treats the grid as a substrate in its own right: what states a cell can hold, why
ordinary and special transmission states both exist, what a colour count buys and what it
cannot, and what happens to a rule when the grid gains dimensions.

Part II builds a machine on Langton's grid: the gates drawn in the 2002 circuit construction,
the chain that computes, the tape, the accumulator, the programmable fold, and the ceiling
that stops all of them.

Part III is about the tape itself, including the one tape in this work that can be read twice,
which is the highway.

Part IV is von Neumann's constructor, transcribed as far as the book allows and stopped where
the book stops.

Part V is the measurement programme on the onset of the highway, which is the evidence the
tape chapters rest on.

The title's claim is narrow and it is a result of this work. A visit flips the cell, so a read
destroys what it reads. That one fact gives the ceiling in Part II, the price of the tape in
Part III, and the reason the highway is the only structure here that restores what it read.

## How to read it

Every claim carries one of four labels.

- **[measured]**: produced by running the automaton on the lattice. The number can be
  regenerated from the archive named in the chapter's reproduction block.
- **[proven]**: an argument from the rule, or from counting. No run is needed to check it.
- **[bound]**: a negative limited by a stated cap, sample, box or search length. A bound is
  never read as a proof, and the limit is always quoted with it.
- **[open]**: unresolved, with what would settle it named.

Every number that depends on a cap, a sample or a box carries that cap or sample beside it. A
number with no qualifier is either exact or a count over everything in its stated class.

Chapters are written so that each can be checked on its own. Each ends with a reproduction
block: the message ids that carried the work, the archive, the scripts, the command, and the
section of the package report where the number appears. The archives are the emails named in
that block, sent from nick-gmail to nick-gmail on 13 and 14 December 2026.

## The record

The paper rests on the cellular-automata record of two days. On 13 December that is the
highway programme: seventeen emails carrying the conjecture attack, the onset distribution,
the size study, the clearance measurement and its proof, the lag and the certificate, and the
paper versions rebuilt as each battery broke something. On 14 December it is the machine and
the constructor: the drawn gates and their digitisation, the chain, the tape, the Cross gate,
the accumulator, the fold, the ceiling, the multi-ant lattice, the colour count, the dimension
work, and von Neumann's 29-state transcription.

Nothing outside cellular automata is cited, counted or compared against. Work of the same two
days on other subjects is not part of this paper and is not alluded to.

Two sources are not ours. The circuit construction and its gate drawings are Gajardo, Moreira
and Goles (2002), read from the arXiv vector preprint so that cell boundaries come off the
drawn grid lines. The 29-state rule and its figures are von Neumann's, as edited by Burks
(1966), read from page images. One external dataset is used once, in Part V, and is flagged
there as unreviewed.

## What the two days confirmed, and what they pushed

A paper that reports two days of testing should say plainly which of its sentences are other
people's, which are ours, and which are ours only in the sense that we tested someone else's.
Both halves are short enough to name here.

**What was confirmed.** Four bodies of other people's work were reproduced here, not assumed.
Gajardo, Moreira and Goles (2002) supply the circuit construction and the drawn gates; those
drawings were digitised cell by cell and run, the gates compute, and two errors in the
reconstruction were found and corrected on the way (chapters 8 and 35). Von Neumann, as edited by
Burks (1966), supplies the 29-state rule and its growth table; the nine growth cases were
reproduced twice over, once from Figure 10 and once from the table on p.275, and the arm's
horizontal advance was reproduced cell for cell from his own printed `11101101110000`
(chapters 3, 22 and 24). Langton's ant supplies the rule and the highway, and the highway's
unboundedness is already proved in the literature and is cited here rather than claimed
(chapters 1 and 7). The external enumeration of two-colour onsets for k = 1 to 5 supplies the
small end of the size relation, and it reproduced byte for byte, on SHA-256, from two
implementations written to different designs, so that maximum is now this work's own number and the
agreement confirms it rather than supplying it (chapters 27 and 33).

**What was pushed.** Seven directions came out of the two days that were not in any of those
sources. Dimension: the sweep reaches d = 76 of a planned 100, with the mechanism exact over 98
(chapter 5). Colour count: the ladder runs to five colours, exhaustively to k = 3, where thirty of the thirty-two
rules never settle at all, and the cyclic negative is proved for every k (chapters 4 and 33). The read-once ceiling and its four closures, three by counting and one by a bounded
search (chapters 14 and 19). The clearance bound, and what it actually measures as against what it
was taken to mean (chapters 21 and 32). The onset distribution and the prelude test, at 10,000
runs and then again at the population level (chapters 28 and 33). The constructor transcription,
with the layer table that says which organs are cell-level and which are not (chapters 23 to 26).
And the tape taxonomy, whose end point is that the highway is the one self-restoring tape in this
work (chapters 17 to 20).

Read that way the paper is not a list of results. It is a confirmation of four external bodies of
work, a set of seven directions pushed past them, and, in chapter 33, the test of which of the
pushed results are properties of the ant and which were properties of a box on one afternoon.

## Conventions

Headings are written N=0, E=1, S=2, W=3, so that heading parity is the parity of that integer.

A value in the machine lives in a two-cell register pair. The left cell of the pair holds the
value; the right cell is the one the ant reads on its way out. A drawn gate reads on its top
row and writes on its bottom row, which is why consecutive rows alternate direction.

Coordinates are lattice coordinates, x increasing east and y increasing north, and a cell is
written (x,y). Steps are ant steps counted from the entry to the lattice unless the text says
otherwise.

Three conventions decide results and are named wherever they matter: the turn convention of
the drawn gates, the register convention just given, and the onset detector of Part V. Each
one moved a number when it changed, and the chapter where it moved says so.


# 1 Cells, quiescence, update

<p align="center">
  <img src="assets/chapters/ch01.jpg" alt="Chapter 1: Cells, quiescence, update — Stratum Research Group" width="720" />
</p>

This chapter fixes the substrate and the vocabulary the rest of the paper uses. It establishes
one thing later chapters rely on: a grid with a quiescent state can be described finitely and
checked cheaply, and the two automata here use that in different ways.

## The lattice

The lattice is the square grid, cells indexed by integer coordinates. Each cell holds one
symbol from a finite alphabet of size k. The automaton reads the symbol in the cell it stands
on, writes a symbol there, and moves; in the two-state case that is the whole rule.

The two automata differ in how time is defined, and the difference matters for every step
count in the paper.

Langton's ant is a single walker. Its step count is the walker's own count, one cell per step,
and there is no other clock. The lattice holds two symbols, called colours, and the walker
carries the heading. Nothing else in the lattice carries state.

von Neumann's 29-state automaton is synchronous. Every cell updates at each time step from its
own state and its neighbours' states, and there is no walker at all. State moves because a cell
that has been excited passes the excitation on, and the direction it passes it in is part of
the cell's own state. Time is shared, and a step is one update of the whole lattice.

Both are cellular automata. A count of ant steps and a count of lattice updates are not
interchangeable, so the paper says which one it means wherever a number is quoted.

## Quiescence

A quiescent state is a resting state: a cell in it stays in it unless a neighbour acts. Burks
defines an initially quiescent automaton as one in which every cell starts in a quiescent
state, and von Neumann's design is built to that definition.

Three things follow, and all three are used later.

A configuration is described finitely. The lattice is infinite, but "all cells quiescent
except these" is a finite description, so a machine can be written down as the list of cells
that are not quiescent.

Growth is visible. A construction is the boundary of the non-quiescent region, so whether the
machine grew is a question about a boundary rather than about a total.

A transcription can be checked cheaply. Put the transcribed cells on the lattice, run it with
no stimulus, and a correct organ sits still. The check is that every cell is in one of the ten
quiescent states and stays there. [measured] The constructing arm head, typed in cell for cell
from two forms of the book's Figure 44, was run for forty steps with no drift, which is the
check Burks' definition demands and the first thing a wrong transcription breaks (chapter 24).

Ten of the 29 states are quiescent, the universal state U among them: a cell in one of those ten
rests, and the check above is that every transcribed cell is in one of them. The other nineteen
do work: excited transmission states, sensitized states, the confluent and the unexcitable state.

## The two-state reduction, and what it costs

Langton's rule is the same substrate with the alphabet cut to two symbols and the transmission
states removed. There is no cell that passes a pulse, so there is no way for state to move
except by the walker carrying it. Everything a cell can say is one bit, and that bit changes
only when the walker visits it.

That single change is the origin of the result the title names. In the 29-state automaton a
cell can be read by a pulse that leaves it quiescent behind itself, because passing a pulse is
what a transmission state does. In the two-state automaton there is no such cell: the walker
that reads a cell has already written it, because writing is what visiting is. Part II turns
that into a theorem about the machine, and Part III turns it into the price of the tape.

## What this chapter does not establish

It does not describe any particular rule, and it does not claim that either automaton is the
more expressive of the two. Chapter 2 gives the state alphabet and the reason for its two
classes; chapter 7 gives Langton's rule and the conventions that decide its behaviour.

## Reproduction

Message ids: 1a275789f2fc752d (stage-one simulator and validations), 1a275da7e9c9d2bb (arm head
transcribed and checked quiescent).
Archives: the attachments of those messages. The simulator is vn29.py, the validation runs are
validate.py and validate2.py, their output is validation-output.txt, and the arm head check is
in the stage-two package vn29_stage2_figure_fidelity.zip.
Commands: `python3 validate.py` and `python3 validate2.py` for the thirteen validations; in the
stage-two package `python3 fig12.py`, `python3 measure.py`, `python3 toolkit.py`.
Where the numbers appear: stage-one report sections 1 and 2 (alphabet, quiescence,
validations); stage-two report section 1.7 and ledger.md (arm head, ten quiescent states,
forty steps).


# 2 Transmission states, ordinary and special, and why they exist

<p align="center">
  <img src="assets/chapters/ch02.jpg" alt="Chapter 2: Transmission states, ordinary and special, and why they exist — Stratum Research Group" width="720" />
</p>

This chapter explains the part of von Neumann's alphabet with no analogue in Langton's ant, and
establishes why the design needs two families of transmission state rather than one. The reason
is a conversion: the families cannot excite each other, and the confluent is the element that
carries a signal across the boundary between them.

## Why a state has to carry a direction

There is no wire in this automaton. A wire is a row of cells that happen to be in states that
pass an excitation along, and a cell can only pass it along if the direction is part of its own
state. So the state of a cell includes a class, a direction and an excitation count. Written as
U for the quiescent state and T for a transmission state, the encoding is

    U,  T_ua e

with u the direction, a the class, ordinary or special, and e the excitation, 0, 1 or 2. The
alphabet has 29 states, ten of them quiescent.

The excitation count is not decoration. A cell goes through it as a pulse arrives and leaves,
and a cell still excited will not accept a second pulse in the same way. Every battery in
chapter 22 exists because of that: the rule is easy to state and easy to get subtly wrong.

## The two classes

An ordinary transmission state is excited by an ordinary pulse and passes it on. A special
transmission state does the same for special pulses. They do not cross: an ordinary stimulus
does not excite a special state, which was validation V9. [measured]

So the design has two separate signalling systems on one lattice. Why both?

Because the machine does two different jobs with the same cells. It carries stimuli, which are
transient and exist only to make something happen elsewhere, and it holds structure, which is
permanent and is what the machine is made of. The two jobs need different states, because a
cell that is part of a built structure must not be destroyed by a passing stimulus, and a
stimulus must not build structure wherever it happens to run.

The families would be useless to each other without an interface, and the design has exactly
one. The confluent fires when its ordinary neighbours point at it: a conjunction over every
ordinary neighbour pointing in, with two units of delay, which was V3. [measured] One input
alone produces nothing, and two permanent inputs mean one pulse never fires it, which is one of
the two bugs the batteries caught in our own reference model. The confluent also converts an
ordinary stimulus into a special one, which was V10. [measured]

That conversion is why both classes exist. A construction signal arrives along ordinary cells
and has to drive special structure; without a cell that changes one into the other, the
construction process and the computing structure could never meet.

## The rest of the alphabet

Sensitized states are the intermediates of growth. A cell receiving the pulse sequence 10000
goes U, U, S-eps, S-0, S-00, S-000, T000, T001, which is Burks' own table on p.154, in order,
from a live wire. [measured] Growth is a sequence of states rather than a jump, and the
sequence is what a transcription has to reproduce.

The reverse process kills, and killing dominates reception, which was V4. [measured] That makes
an unexcitable region a barrier rather than a slow wire, and it is why a machine can be confined
by structure rather than by distance.

The unexcitable state is stable and a lone pulse cannot excite it, V1, and a four-cell loop
circulates a pulse with measured period 4, V5. [measured] Both are needed: the first for
barriers, the second for anything that has to repeat.

## What this chapter does not establish

It does not reproduce the rule. The rule's nine growth cases, and the fact that they are
printed twice in the book, are chapter 3. The alphabet is quoted here only far enough to
explain why the two classes exist.

## Reproduction

Message ids: 1a275789f2fc752d (stage one, thirteen validations), 1a2757e6d36f0077 (the 877-case
battery, where the two model bugs were found).
Archives: vn29.py, validate.py, validate2.py and validation-output.txt from the first;
vn29_subtlety_batteries.zip from the second, with report.txt, mutation_table.txt and the three
case files.
Commands: `python3 validate.py` and `python3 validate2.py` for V1 to V13; `sh run_all.sh` in the
battery package regenerates all 877 cases and the mutation matrix.
Where the numbers appear: stage-one report section 2 (V1 to V13, one line each); battery report
sections 1 and 2 (38/38, 251/251, 588/588, and the eight mutations).


# 3 The growth rule: nine cases, confirmed twice

<p align="center">
  <img src="assets/chapters/ch03.jpg" alt="Chapter 3: The growth rule: nine cases, confirmed twice — Stratum Research Group" width="720" />
</p>

This chapter establishes the growth rule of the 29-state automaton, and the reading of the
book's symbol strings that makes it usable. Two things are settled here: the nine pulse
sequences and the state each produces, printed twice in the book and reproduced nine for nine;
and the fact that a symbol string is a schedule of states produced over time, not a static
assignment of cells.

## The nine cases

Page 275 prints the complete table of pulse sequences into a cell in state U, and the state
each produces. [measured] Every one was run on the simulator, nine for nine.

| pulse sequence | state produced |
|---|---|
| 10000 | ordinary-right |
| 10001 | ordinary-up |
| 1001  | ordinary-left |
| 1010  | ordinary-down |
| 1011  | special-right |
| 1100  | special-up |
| 1101  | special-left |
| 1110  | special-down |
| 1111  | confluent |

The same rule is drawn as a tree in Figure 10, thirty-eight pages away. The simulator was built
from the figure and then checked against the table, so the one part of the construction that
rested on a single drawing now rests on two independent statements in the book. [measured] That
is the whole of what "confirmed twice" means here, and it is worth stating plainly because it is
the only place in the constructor work where the book checks itself.

## Why the rule has this shape

The nine sequences are not nine arbitrary codes. Read as a binary tree, each bit decides whether
the next step takes the ordinary branch or the special one, until the last two bits choose the
direction or the confluent. So the first bit chooses the class, which is the same two families
chapter 2 described, and the remaining bits choose the direction inside that class. The
confluent is the exception: it is reached by 1111, which is the special branch with no direction
chosen.

That structure is what makes the alphabet's two classes operational rather than decorative. A
growth signal carries its own class, and the cell it lands in takes that class. A construction
signal along ordinary cells therefore builds ordinary structure, which is why the confluent has
to exist as a converter (chapter 2, V10).

## The symbol strings are a schedule

Page 274 explains the notation of Figures 44 to 50, and the sentence that matters says the
string gives the quiescent states produced by a pulse sequence. That is a temporal reading: the
string is what the head produces, in order, as the sequence is driven in, not a picture of the
cells at the end.

The test is direct. Drive Figure 46(b)'s five sub-sequences one at a time and record which cell
changes at each stage. [measured] Each changes exactly one cell, in the order the string lists
them: the first kills A2 to U, the second grows A2 to ordinary-up, the third changes A1, the
fourth changes B1, and the fifth does nothing.

That confirms the schedule reading and it does not confirm the drive. The states produced are
not the ones the symbols name: the sub-sequence the string marks as left leaves an ordinary-right
cell, the one marked down also leaves ordinary-right, and the last does nothing at all. So the
mechanism is demonstrated and the schedule is not yet right. Two candidate causes are named and
neither is tested: the sub-sequences may need gaps between them, or a cell still in a
transmission state may refuse a growth sequence, in which case the kill has to complete before
construction starts. Each is one run.

This distinction, mechanism against schedule, is carried into chapter 24 rather than smoothed
over, because the arm's vertical advance depends on it.

## The decode, and what it is used for

The strings are written in the book's own compressed notation, and the compression is
additive: a digit run is one stimulus, and strings concatenate. The retreat example on p.275
decodes as 1 + 1011 + 1 + 1111 = 1101111111, which is the sequence that leaves a cell holding a
confluent. [proven] from the notation and [measured] as a run.

The decode is what makes the arm's operations reproducible rather than readable. Chapter 24
reproduces the horizontal advance from the book's own printed sequence using exactly this
decode; without it the strings in Figures 44 to 50 are notation, not instructions.

## What this chapter does not establish

It does not establish the vertical advance, the retreats, or any assembled organ. It also does
not claim the p.275 table is the book's only statement of the rule: the figure and the table
agree, and that agreement is the evidence, not the table alone.

## Reproduction

Message ids: 1a27628e9d8ee0b6 (rule confirmed twice, and the construction algorithm found),
1a27629a7f148dfb (the schedule test on Figure 46(b)), 1a276288e103440f (the arm's horizontal
advance reproduced from 11101101110000).
Archive: vn29_stage2_figure_fidelity.zip, attached to 1a27627f8e5a9c63 and updated in place by
each later run; the simulator is vn29.py and the figure work is fig12.py, measure.py and
toolkit.py.
Commands: `python3 vn29.py` drives a pulse sequence into a cell; the stage-two report's own
commands (`python3 fig12.py`, `python3 measure.py`, `python3 toolkit.py`) regenerate the figure
checks; `sh run_all.sh` in the package regenerates the rest.
Where the numbers appear: the stage-two report, which each run rewrites in place, and the
message that carried the run: nine for nine in 1a27628e9d8ee0b6, the five sub-sequences in
1a27629a7f148dfb, the decode and the arm advance in 1a276288e103440f.


# 4 Colour count, and what a read costs

<p align="center">
  <img src="assets/chapters/ch04.jpg" alt="Chapter 4: Colour count, and what a read costs — Stratum Research Group" width="720" />
</p>

This chapter establishes what a colour count buys on this grid, and what it cannot buy. Two
results carry it. In the rule space the literature uses, no cell can be read twice at any
colour count, and the reason is one line long. Where a cell may write back the colour it read,
a non-destructive read exists at three colours, and a re-readable tape then costs about 2^N
cells, which makes it a lookup table rather than a tape.

## The cyclic negative, for all k

In the cyclic rule space a visited cell advances to the next colour, and the turn taken is a
function of the colour read. The claim is that no cell can be read twice, at any k.

The argument. A cell visited m times holds m different colours, one per visit. For the route to
repeat, the turn must be the same on every visit, so all m turns must be equal. For the bit to
be recoverable, the two colours in play must turn differently. Both cannot hold. The count of
colours is irrelevant and m can be a hundred. [proven]

The count backs it. All 364 rules of the cyclic spaces for k = 2, 3 and 4 were run, in both the
two-turn alphabet (left, right) and the four-turn alphabet (straight, left, u-turn, right). Not
one rule both keeps its route and keeps its bit. [measured]

| k | alphabet | rules | route repeats | bit every pass | both |
|---|---|---|---|---|---|
| 2 | L,R | 4 | 2 | 2 | 0 |
| 2 | 4-turn | 16 | 4 | 12 | 0 |
| 3 | L,R | 8 | 2 | 0 | 0 |
| 3 | 4-turn | 64 | 4 | 24 | 0 |
| 4 | L,R | 16 | 2 | 2 | 0 |
| 4 | 4-turn | 256 | 4 | 84 | 0 |

The bit does survive in a weaker sense. The colour a cell is left holding separates the two bit
values in every rule, and the bit is recoverable from the exit heading on every pass if the
reader knows which pass it is on: 2 of 4 rules at k = 2, 24 of 64 at k = 3, 84 of 256 at k = 4.
[measured] The route does not survive, and the route is what a machine needs.

## The write-back read, and three colours as the minimum

Drop the requirement that a visit must change the cell. A rule then assigns each colour a turn
and a colour to write, and the write may be the colour it read, so a cell can be a fixed point.

| k | rules in space | rules with the read | canonical forms |
|---|---|---|---|
| 2 | 64 | 0 | 0 |
| 3 | 1,728 | 6 | 1 |
| 4 | 65,536 | 348 | 10 |

A read needs three roles: a wire that goes straight, a cell that turns left for zero, and a cell
that turns right for one. Three roles need three colours, and two colours can fill only two of
them. [proven] Four colours add rules, 6 to 348, and add nothing to the basic cell. [measured]

So the destructive read is not a property of the colour count and not a property of locality. It
is a property of the flip. An automaton that must advance the cell it stands on cannot be read
twice; one that may leave the cell alone can.

Density follows the same accounting. Usable bits per cell is 0.0 at k = 2, 1.0 at k = 3 and
1.585 at k = 4, and it stays at 1.585 for k = 5 and 6, because the turn group has four elements
and one of them is the wire. [measured] Behaviours per cell go 64, 1,728 and 65,536 for k = 2,
3 and 4, but a chain realises four heading maps at every length and every k.

## The 2^N tree, and why it is a floor

A write-back read of N bits was built as a tree. Each bit string ends on its own leaf, no cell
is changed, and the tree reads identically on passes 1, 2 and 3. [measured]

| N | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| cells | 3 | 12 | 37 | 102 | 263 | 648 |
| steps a pass | 2 | 6 | 14 | 30 | 62 | 126 |

The cost is not an implementation choice. With write-back cells the ant is reversible, so
reading N bits is an injection from 2^N tapes into (cell, heading) states, four headings per
cell, which gives a floor of 2^N/4 cells. And a visit rotates the heading by an amount fixed by
the cell's colour; rotations act freely on four headings, so a cell can fork a route and can
never merge one, so routes cannot be shared. [proven]

That floor is what turns a reusable tape into a lookup table. The re-readable tape is not a
tape.

## The merge negative, and dual rail

A merge cell cannot serve both branches. At k = 2, 3 and 4 no cell sends two different entry
headings to the same exit and is left in the same colour for both, because a turn permutes the
four headings. [measured] The merged corridor costs 11, 22, 33, 44, 55 and 66 cells for N = 1
to 6, against the tree's 3, 12, 37, 102, 263 and 648, so the crossover in cells is N = 3, where 33 beats 37, but
the corridor reads 2 tapes out of 2^N from N = 2 up. The saving is in cells, not in reads, and
the destruction moves from the tape to the merge cells. [measured]

Dual rail does not rescue a register read either: 0 of 10 register pairs hold a complementary
pair on every row. [measured] What the two-ant pair read delivers is a dual-rail pair for the
escaping value only, which moves the defect from polarity to availability (chapter 15).

## What this chapter does not establish

It does not claim that no geometry admits a cheaper re-readable tape, only that this one does
not: the injection floor is a statement about reversible reads in this geometry. It also does
not claim the k = 5 space is closed; 20,000 of 3,200,000 rules were sampled, so a rare rule is
not excluded. [open]

## Reproduction

Message ids: 1a275aa51df3fefb (the cyclic negative, the write-back read and the 2^N tree),
1a275ae59dce5a61 (the merge negative), 1a275d3afaf5a8d2 (dual rail, shared with chapter 15).
Archives: the attachments of those messages; the colour work runs from a single engine, which is
validated 14 of 14 against published numbers including the LLLR trace word of arXiv:2506.10482
(52 symbols, exact match at offset 105), the period-52 highway, the 105-step onset, and the
cells-visited counts at 10^6 steps for RLR (29,524), LLRR (6,654) and LRRRRRLLR (238,136).
Commands: `sh run_all.sh` in each package regenerates the tables; the five-colour census is the
one sampled run, seed 12345, 20,000 of 3,200,000 rules, and the mark/restore search enumerates
all 3,200,000.
Where the numbers appear: the reports attached to 1a275aa51df3fefb and 1a275ae59dce5a61, and
note 04 sections 1.1 to 1.7 of the project notes.


# 5 Dimension

<p align="center">
  <img src="assets/chapters/ch05.jpg" alt="Chapter 5: Dimension — Stratum Research Group" width="720" />
</p>

This chapter establishes what happens to the substrate when the grid gains dimensions. Three things
are settled: the parity invariant of chapter 9 is universal in two dimensions and contingent above
them; the dimension that matters is the effective one, the rank of the span the heading can reach;
and settling falls with dimension, on a sample, with the fall best described by log d and not
explained by rank.

## The invariant, and its contingency

In two dimensions the invariant is (x + y + heading) mod 2, the one chapter 9 uses. In n dimensions
every step moves one cell along one axis, so position parity always flips, and the only possible
invariant of this family is

    I(p, o) = (sum of p_i mod 2) XOR f(o)

conserved for every board if and only if there is a labelling f of the orientations with f(sigma_c(o))
= f(o) XOR 1 for every orientation and both colours. That is exactly the condition that the
undirected graph on orientations with edges {o, sigma_c(o)} is bipartite. [proven]

Two consequences follow. An odd cycle in either colour map kills the invariant. And a 120 degree
rotation has 3-cycles, so any rule containing one is out.

| dimension | rules with the invariant |
|---|---|
| 2 | 4 of 4, universal |
| 3 | 213 of 576, 37 per cent |
| 4 | 215 of 400 sampled, 54 per cent |

[proven] for 2 and 3 by counting the finite quotient, [measured] for the 4D sample. In 3D, 351 rules
have an odd orientation cycle, 320 contain a 120 degree rotation and none of those has the invariant,
and of the 256 rules with no 120 degree rotation 213 have it and 43 still fail, because two even-cycle
maps can combine into an odd cycle. [proven]

Empirically, every run checks the invariant at every step: 213 rules at 20,000 steps each, 4,260,000
states, zero violations. [measured]

What it costs the router is the point. The 2D placement rule of chapter 9 is a consequence of this
invariant. In 3D the invariant is contingent, so a router has to test bipartiteness once per rule and
then apply or drop the constraint. The rolling-cube rules that buy genuine 3D motion, [R:RL] and
[R:LR], do not have the invariant: freedom and routing constraint trade directly.

## Three dimensions

All 576 three-dimensional rules were run at 100,000 steps. [measured]

The rule this work started from, turn plus or minus 90 degrees about the ant's own up axis, is a two
dimensional ant: both turns leave the up axis untouched, so every move stays in the plane
perpendicular to it. Reachable heading span rank 2, visited set with extent in two axes, and the run
reproduces the 2D numbers exactly, period 104 with onset at step 9,977. 160 of the 576 rules are
secretly lower dimensional in the same way; the other 416 are genuinely 3D.

There is no 3D highway. All 576 rules settle within 100,000 steps. Of the 516 translating regimes,
496 start at step 0, 344 reach a period of 3 or less, and 340 are both. Those are three counts over
overlapping sets and not one count, and the 13 December report fused them into the single sentence
"496 start at step 0 with period 3 or less", which is wrong; the corrections chapter records it.
The only long-period structure anywhere in the 3D rule space is the 2D highway itself, in four
rules, sitting in rotated planes.

At a fair step budget, all 576 at 30,000 steps to match the 4D sample, the split is 512 translating,
60 periodic and 4 unbounded, so 0.7 per cent of 3D rules fail to settle against 24.3 per cent in 4D.
[measured] Stability was checked by reclassifying 60 seeded rules at 300,000 steps: 60 of 60 agree
with their 100,000-step verdict.

## Four dimensions

In 4D there are six coordinate 2-planes and rotations can act in two orthogonal planes at once, so
"turn left" is not defined. The frame carries 192 orientations, against 24 in 3D. [measured]

What decides everything is the effective dimension, the rank of the span the heading can ever reach.
It is computed exactly, before any run, and it is an upper bound on the dimension of the motion.

The two obvious generalisations are not four dimensional. A single plane rotation caps at rank 3, and
a coordinate double rotation including the isoclinic case also caps at rank 3, and neither ever
produces a run that fails to settle. [measured] Generic 4D rules reach rank 4 in 72 per cent of the
space, and that is where 136 of the 146 non-settling runs live; extended to 200,000 steps, 133 of
them still have not settled.

PCA gives eleven components for 90 per cent of the variance, so there is no single hidden parameter,
and the outcome rows load negatively on the same axis as effective dimension: more dimensions, less
likely to settle. Sobol first-order indices are all small, largest 0.12, against totals near 0.34, so
it is interaction rather than any one rule parameter. [measured]

## The sweep

200 random rules per dimension, uniform over the two-generator rule space, 20,000 steps each, period
cap 2,000, seed 20261214 keyed on d. Dimensions 3 to 76, which is 14,800 rules. [measured]

No dimension in this sweep is censused. The rule space is 576 at d = 3, 36,864 at d = 4, 1.5e7 at
d = 5 and 2.1e9 at d = 6, so every dimension here is a sample of 200, with a standard error of about
3.5 points at p = 0.5 and Wilson intervals on every point.

Settling falls steadily with dimension: 1.000 at d = 3, and 0.500 at d = 76 with an interval of 0.431
to 0.569. It never rises above the 4D value.

| predictor | slope | intercept | r squared |
|---|---|---|---|
| d | -0.00511 | 0.8114 | 0.732 |
| log d | -0.15266 | 1.1369 | 0.846 |
| mean effective rank | -0.00509 | 0.8102 | 0.733 |

So log d fits best, and rank does not explain the decline: a predictor built from the mean effective
rank does no better than dimension itself.

The budget test is the direct check on the obvious objection, that a fixed budget truncates late
settles harder the higher the dimension goes. The same rules were re-run at 60,000 steps with the
period cap raised to 5,000, and at 200,000 steps for two sizes. [measured]

| d | steps | n | settled | sweep at 20k | change |
|---|---|---|---|---|---|
| 50 | 60,000 | 100 | 0.440 | 0.425 | +0.015 |
| 60 | 200,000 | 50 | 0.540 | 0.550 | -0.010 |
| 70 | 60,000 | 100 | 0.480 | 0.480 | 0.000 |
| 90 | 60,000 | 100 | 0.490 | not run | |
| 100 | 60,000 | 100 | 0.570 | not run | |
| 100 | 200,000 | 50 | 0.580 | not run | |

Ten times the budget does not move the number, so the decline is a property of the sample rather
than of the truncation.

## The even-dimension split, and what became of it

The hypothesis this work started from was that 4D is a sink trap and 5D and above do better, with
settling an even-dimension property. The sharp form was that in even d one generator can be
isoclinic, so a single generator reaches effective rank d and commutes with itself, locking the
heading onto a torus, while in odd d every rotation fixes an axis.

The prediction is refuted on this sample. The trend is monotone down, not up, and it never rises
above 4D.

The parity split is now a small effect and not a significant one: even 0.5896 against odd 0.6299, a
difference of -0.0403, with a one-sided permutation p of 0.0838. [measured] Even dimensions whose
whole interval lies below both odd neighbours are 4 and 6, two of the 37 even dimensions in the
sweep. The spectral test agrees: the period-2 component has power 0.0300 against a permutation null
95th percentile of 0.0631, p = 0.1832, and periods 3 and 4 are empty at p = 0.9988 and 0.8885. The
autocorrelation at lag 2 is 0.8234, which is real, but it is carried by the first few dimensions and
by the overall downward trend.

What survives is worth keeping. Rules whose effective rank is below d settle the same in both
parities, 597 of 783, and rules built only from 90 and 180 degree rotations settle 1.000, 153 of 153,
in both parities. So the parity effect, whatever it is, lives entirely in the full-rank rules.

Read as usability, which is interpretation and not measurement: a settled rule is a function, a fixed
orbit that reproduces itself from the same start, and the confined lower-dimensional rules are the
cleanest such components. That is the same object as the 160 of 576 3D rules that are secretly lower
dimensional.

## The mechanism, built rather than sampled

The single-generator question was settled by construction rather than by the sample, over all 98
dimensions. [proven]

A single rotation moves a heading on a circle, so a single generator has effective rank at most 2.
The isoclinic 90 degree generator is rank 2 and confines the ant to the plane of the pair it swaps,
with period 8 in all 49 even dimensions. Rank d from one generator does happen, through the
d-cycle-with-a-sign, and it happens in odd d as well, with period 4d in every d from 3 to 100.

So the isoclinic mechanism that motivated the hypothesis does not do what the hypothesis needed, and
rank d from a single generator is not an even-dimension property.

## What this chapter does not establish

It does not census any dimension above 3: every point is a sample of 200 rules. It does not explain
the decline with dimension; log d fits and nothing here says why. The sweep reached d = 76 of a
planned 100, and the remaining dimensions resume from the saved files with the package's own
`./run_all.sh sweep`, which regenerates the map and the tables over the full range when they run.
And it does not claim the even-dimension effect is absent: it claims it is small, unsupported by the
permutation test over this range, and confined to the full-rank rules.

## Reproduction

Message ids: 1a27580ea15460b3 (the 3D and 4D battery), 1a2762b8ca823551 (the sweep to d = 76, the
decline, the parity and spectral tests and the budget test), 1a275df016c871cc (the earlier d = 3 to
68 map, superseded on range).
Archives: langton_hd_battery_2026-12-14.zip with six scripts, run_all.sh, one log per run and the
JSON results; sink_trap_package.zip with every .py, every log including both budget runs, the
analysis and budget JSONs, report.txt, pca_output.txt, tables_map.txt, tables_settling.txt,
tables_spectral.txt, tables_sobol_morris.txt, tables_mi_kmeans.txt and plot_settling.png.
Commands: `sh run_all.sh` in the battery package runs the 3D census and the 4D sample in about three
minutes (numpy and scipy); `./run_all.sh sweep` in the sink-trap package resumes the sweep from the
saved files and regenerates the report and tables.
Where the numbers appear: REPORT.md in the battery package (576 rules, 160 secretly lower
dimensional, the 30,000-step split, the 4D sample and the PCA); report.txt, the loose attachment of
1a2762b8ca823551, sections 1, 1b, 2, 3,
4 and 5 (the map, the three fits, the budget test, the parity and spectral tests, the mechanism
families).
The three tables are also loose attachments of 1a2762b8ca823551, outside the zip, where a checker can
read them without unpacking anything: `tables_map.txt` 5,818 bytes, `tables_settling.txt` 7,819
bytes, `tables_spectral.txt` 948 bytes.


# 6 What the substrate will not do

<p align="center">
  <img src="assets/chapters/ch06.jpg" alt="Chapter 6: What the substrate will not do — Stratum Research Group" width="720" />
</p>

This chapter collects Part I's negatives in one place, because they are results and they are easier
to use as a list than as conclusions scattered through five chapters. Each entry is a route that was
tried and closed, with the kind of closure and where the proof or the bound lives.

| route | status | kind | chapter |
|---|---|---|---|
| read a cell twice in the cyclic rule space, at any k | impossible | proven | 4 |
| read with two colours and write-back | impossible | proven | 4 |
| more usable capacity than 1.585 bits per cell | impossible | proven | 4 |
| merge cells to beat the 2^N floor | no saving in reads | measured | 4 |
| dual rail to rescue a register read | 0 of 10 register pairs | measured | 4 |
| native addition on a chain of write-back cells | impossible | proven | 4 |
| a 3D highway | none in 576 rules | measured | 5 |
| more routing from 4D than 3D | no | measured | 5 |
| the parity invariant as a law above 2D | contingent, 213 of 576 | proven and measured | 5 |
| the drawn gates lifted into 3D | 1 of 576 rules, and it stays in its plane | measured | 16 |

Read as one statement: the substrate is rich enough to hold state, pass state, and restore state
under rules that may leave a cell alone, and every attempt to get more than that from it, more
capacity per cell, a cheaper reusable tape, a third dimension of routing freedom, fails for a reason
that is stated and measured rather than assumed.

Two of these are worth a sentence more than the table gives.

The capacity ceiling is not a limit of cleverness. Usable bits per cell is 0.0, 1.0 and 1.585 for
k = 2, 3 and 4, and stays at 1.585 for k = 5 and 6, because the turn group has four elements and one
of them has to be the wire. More colours buy more rules, 64 to 1,728 to 65,536 behaviours per cell,
and nothing more in what a cell can hold.

The dimensional ceiling is not a failure of the ant. Every genuinely 3D rule still settles, which is
what makes the ant usable as a signal in three dimensions. What 3D does not give is a gate set: the
drawn gates lift for exactly one rule, and it never leaves its plane. That is chapter 16's result
and it is why Part II ends where it does.

## What this chapter does not establish

It does not claim these are all the negatives, only that they are the ones this work closed. And it
does not claim any of them holds outside the class it was proved or measured on: the capacity result
is about the turn group on this lattice, and the dimensional results are about the two-generator
rule space with rotations from the lattice frame.

## Reproduction

No new measurement. Each row names its chapter, and each chapter names its message ids, archive,
scripts and command in its own reproduction block. The proven rows are arguments in chapters 4 and
5; the measured rows are counts over the full class named beside them.


# 7 The rule, the ant, and the conventions

<p align="center">
  <img src="assets/chapters/ch07.jpg" alt="Chapter 7: The rule, the ant, and the conventions — Stratum Research Group" width="720" />
</p>

This chapter states Langton's rule and the conventions that decide every number in Parts II, III
and V. The conventions are not housekeeping: three of them moved a published number when they
changed, and each is named here so that a later chapter can say which one it used.

## The rule

A cell is white or black. An ant stands on a cell and faces one of four directions. At each step
it reads the colour of the cell it is on, turns right if the cell is white and left if it is
black, flips the cell, and steps forward one cell in its new heading. That is the whole rule.
[proven] as a definition, and every number in the paper is a consequence of it.

Started on an empty grid the ant does three things. For a few hundred steps it draws small
symmetric figures. For about ten thousand steps it scribbles an irregular blob with no visible
order. Then it enters a cycle of 104 steps that repeats for ever and carries it two cells along
each axis per cycle, laying a straight band behind it. [measured]

The cycle contains 58 right turns and 46 left turns, which is why the heading is restored, and
it leaves 12 new black cells per period. The speed is 2 times root 2 over 104, which is root 2
over 52, cells per step. The exact onset from the empty grid is 9,977 steps in the turn trace,
or 9,978 if the count starts at the first periodic step. [measured]

Three framing facts are used later and none of them is ours. The path is unbounded for every
initial colouring, proved by Bunimovich and Troubetzkoy in 1992; the theorem is widely called
the Cohen-Kong theorem, and that name entered the literature through a 1994 column, not through
the proof. A single ant on a finite configuration can evaluate any boolean circuit, so
predicting its behaviour is P-hard (Gajardo, Moreira and Goles, 2002). The highway is
conjectured to be unavoidable for any configuration with finitely many black cells; that is
open in general and proved for the one-black-cell case by Hao Ke, whose Lean 4 formalisation is
cited here and not described.

## Convention 1: the detector

A highway is a cycle, so the test is on positions. Keep the last 728 positions and every 104
steps compare the most recent 104 with the 104 before them. They must agree to a constant
nonzero drift, and the same drift must hold for six consecutive period pairs. A pair that
repeats with zero drift does not count, and a pair that repeats with a different drift breaks
the run. Onset is reported at the second block of a consistent pair, which places it about one
period after the road physically starts, identically in every run. [measured]

The six-pair rule is not decoration. With the single-pair version, 3 runs in 500 fired early on
a coincidence, by 26,416, 297,336 and 426,192 steps. [measured] It is also a quantity that costs
clear plane, which chapter 21 measures at 1.88 cells per pair.

## Convention 2: the certificate

After the detector fires, the run continues for 200 further periods and the last 21 periods are
checked for two things: that the read pattern, meaning the colour read and the heading at every
one of the 104 steps of a period, is identical period on period, and that the displacement over
m periods is exactly m times the one-period drift, for m up to 20. The certificate number is how
many consecutive periods both conditions hold for, and 20 is a pass. [measured]

The certificate is stronger than the detector, which compares positions only, and it is not a
proof of permanence. Chapter 21 measures both what it catches and what it misses; the miss is
that it passes any periodic translating orbit, including a straight diagonal drift from a rule
that never reads a cell.

## Convention 3: the two distances, and the onset convention

Version 1 of the highway work reported one number, 22 cells, and described it as the distance
past the edge at which the road forms. There are two such distances and they differ by about 14
cells.

The maximum-radius distance is the largest Chebyshev radius from the ant's start reached before
onset, minus the material's half-width. The onset-position distance is the Chebyshev distance
from the ant's position at the moment the detector fires to the material. The first is larger
because the ant reaches its farthest radius several periods before the detector is willing to
declare the road, and travels back inward or sideways in between. Both are invariant across
material size and they are not the same quantity. This paper says "the road forms about 24
cells out" for the maximum-radius measure and "the ant is 10 cells outside the material when the
road is declared" for the other, and never mixes them. [measured]

A fourth convention, the onset convention itself, moved a number by more than either distance
measure did. An independent reimplementation that declares onset about ten periods later
measures 32 to 34 cells on the maximum-radius measure where this programme measures 22. A
constant offset cannot move a slope and does not move an invariance claim, but it does move this
number, so any comparison of the distance has to fix the convention first. [measured]

## What this chapter does not establish

It does not establish anything about the drawn gates or the machine, which begin in chapter 8.
It does not restate the literature, and the three framing facts are named only so that later
chapters can rely on them without repeating the citations.

## Reproduction

Message ids: 1a2707b2c330eacc (paper version 3, where the conventions are stated in this form),
1a26f9630f1908d8 (the empty-grid onset and the cycle arithmetic), 1a2703f69cabdd56 (the
single-pair early fires and the certificate).
Archives: the version 3 zip (campaign runs, scripts and JSONs) and the onset package attached to
1a26f9630f1908d8; the C detector is `src/antx.c` and `src/antsim.c` in the version 3 package, with `ant.c` in the
battery package of 1a26fea88c0850ca, and it reproduces the Python detector bit for bit on every
shared run and evaluates the certificate with `--certat`.
Commands: `gcc -O2 -o antx src/antx.c -lm` and `gcc -O2 -o antsim src/antsim.c -lm` in the version 3
package, or `gcc -O2 -o ant ant.c` in the battery package, then the binary with `--certat` to
evaluate the certificate at fixed times; the Python side is langton.py in the census package attached to 1a274c58e7a76e8e.
Where the numbers appear: paper version 3 sections 1 and 2; the onset email for the 9,977 and
the 58/46/12 counts; the certificate email for the 3-in-500 early fires.


# 8 The drawn library

<p align="center">
  <img src="assets/chapters/ch08.jpg" alt="Chapter 8: The drawn library — Stratum Research Group" width="720" />
</p>

This chapter establishes what the 2002 circuit construction actually draws, gate by gate, as
measured rather than as described. It also records the two transcription errors that had to be
fixed before any gate could be trusted, because both changed a verdict and both are the kind of
error a reader reproducing the work will make.

## Source and method

The source is Gajardo, Moreira and Goles (2002), read from the arXiv vector preprint
(nlin/0306022) rather than the journal scan. Page 7 of the preprint is vector: every cell is a
drawn path, there is no raster image anywhere in the file. So the grid comes off the drawn grid
lines, each cell is classified by fill colour, and the cell boundaries are not estimated. [measured]

Three independent passes agree on the register cells: classification by fill colour, a pass that
drops the annotation strokes and reads the fill underneath, and arithmetic on the drawn register
boxes against the fitted pitch. The annotation rectangles are outlines with no fill, so the
lattice shows through and the cells under them are recoverable exactly.

A register is a two-cell pair. A drawn gate reads on its top row and writes on its bottom row,
which is why consecutive rows alternate direction in the 2002 paper's own Figure 9.

## The gates

AND, Figure 6. Computes on all four input pairs, in 124, 124, 132 and 224 steps to its exit for
00, 01, 10 and 11. [measured] Entry (0,5) east; output register (9,21) and (10,21); 616 lattice
cells in the bounding box.

NOT, drawn beside the AND, left to right. 76 steps for input 0 and 48 for input 1. [measured]

Every gate step count in this paper is a count to the exit, meaning the step on which the ant leaves
the exit cell. The package archives print arrival at the exit cell under the same header, and that
is one step less: the AND's arrivals are 123, 123, 131 and 223, its exits 124, 124, 132 and 224, and
124 + 92 + 76 = 292 is the NAND figure of chapter 9. Where a number below comes from an archive
rather than from a run, it is the exit count.

Copy, Figure 8. Copies. Input 00 gives 00 in 108 steps, leaving east at (21,5); input 11 gives
11 in 144 steps; mixed pairs read the left cell of the pair, 10 giving 11 in 148 steps and 01
giving 00 in 108. [measured] Registers (8,0),(9,0) in and (9,22),(10,22) out. The figure is
drawn at a different scale from Figure 6: 5.778 by 5.244 points, against the AND's 5.621 by
5.333, and at the correct pitch the Copy's input strip is 2.006 by 1.037 cells and its output
strip 1.924 by 1.083, so both are two cells by one, which is the register convention.

Cross, Figure 7. 289 to-right cells on a 50 by 37 lattice, pitch 3.5973 by 3.5921 points.
out1 equals in1 and out2 equals in2, and the wires swap sides: input 1 at columns 8 and 9
arrives at output 1 at columns 36 and 37, input 2 at 36 and 37 arrives at output 2 back at 8 and
9. Steps 252, 900, 1324 and 1860 for 00, 01, 10 and 11. [measured] With both inputs set the ant
visits all four output cells in one 1,860-step trajectory, and the two crossings share 112 steps
where the separate costs would sum to 1,972. The ten lettered boxes on the drawing are labels,
not hidden gate cells: stamping the Figure 5 sub-gate patterns into them breaks the gate, with 3
of the 4 input pairs reaching the exit and the outputs wrong, while the drawn cells alone pass
all four.

Duplicate. Three white register strips are visible in the drawing, and the gate itself has not
been digitised or run. [open]

## The two transcription errors

The first cost a day of the wrong conclusion. The gate was first rebuilt from the journal scan
and did not compute: with both inputs true the ant turned around and walked back out of the
entrance. [measured] Two things were wrong and each alone was enough to break it. The input-2
bit sat on column 13 while the register box is drawn over columns 16 and 17, under the words
"input 2"; with the bit where the box is, true and true routes down the stem and turns the
output register true. And the dashed gap below the gate was read as a break in the lattice when
it is a drawing break: closing the blank row makes the gate work, and the construction is
parity-sensitive there, so one or three blank rows work and zero or two do not.

The second was the same error in the other direction. The Copy gate was reported as not copying,
and the cause was a retained row: the drawing detaches the output register with a dashed break
and the extraction kept that break as a lattice row. Closed up, the same closure the AND needed,
the same cells copy correctly. [measured] The register cells never changed: (8,0),(9,0) in and
(9,22),(10,22) out either way. With the break kept, the same cells give 00 to 00 in 108 steps and
11 to 00 in 1,384, which was the reported negative.

Both errors are recorded because both are reproducible and both are invisible in the final
numbers. A reader who extracts these figures will meet the same dashed breaks, and the only
protection is to close them and check the truth table.

## What the library is, and what it is not

Four gates are digitised and run: AND, NOT, Copy and Cross. Duplicate is drawn but not
digitised. Every gate writes its answer into an output register as a colour, which is why the
library composes at all: the next gate reads a colour. Chapter 9 turns that into a chaining
rule, and chapter 16 shows that a gate drawn to emit a lane instead cannot be chained.

## Reproduction

Message ids: 1a2708d4aa0246eb (the AND and NOT rebuilt from the preprint), 1a2757b1675bf6b3 (the
tape package, whose `verify.py` is the only place the Copy gate is reproduced), 1a274e6aa6693135
(right-to-left variants and the register hand-off), 1a2758770029b7d7 (the Cross gate).
Archives: langton-ant-gate-arxiv-2026-12-13.zip with ant_gate.py.txt and the extraction data;
r2l-gates-2026-12-14.zip with results.json; the tape package of 1a2757b1675bf6b3 with `verify.py`,
`lab.py` and the gate lattices; cross_package.zip with the extracted cells and labels, report.txt,
pca_output.txt, tables_sobol_morris.txt and tables_mi_kmeans.txt.
Commands: `python3 ant_gate.py` reproduces the AND and NOT truth tables from the extracted cells;
`python3 verify.py` in the tape package reproduces AND 124/124/132/224, NOT 76/48 and Copy
108/144, all three from the drawn lattices; `sh run_all.sh` in the right-to-left package
regenerates the symmetry variants and the hand-off; section 7 of the Cross report gives the exact
command for each Cross run.
Where the numbers appear: the gate report attached to 1a2708d4aa0246eb (AND, NOT, steps, cells,
pitches); the tape package's verify log (the three truth tables and the 76-cell Copy body);
r2l-report.txt (the sixteen symmetry variants, the OR table); the Cross report for the 289 cells,
the truth table and the label test.
One caveat on the Copy gate. The 108 and 144 steps appear in the bodies of 1a274e9d69ae90f8 and
1a274f1398d92e78, the email that withdrew the Copy result and the one that restored it, and
neither message carries an attachment. Copy is reproduced only from the tape package's
`verify.py`, which is why that package and not those two messages is the citation for it here.


# 9 Chaining: the parity invariant, and the chain that computes

<p align="center">
  <img src="assets/chapters/ch09.jpg" alt="Chapter 9: Chaining: the parity invariant, and the chain that computes — Stratum Research Group" width="720" />
</p>

This chapter establishes why two gates can or cannot be stacked, and gives the chain that
computes. Two results carry it. A state the construction was trying to reach is not an ant
state at all, which closes a class of routing attempts by proof rather than by search. And the
gate that satisfies the resulting rule is already in the drawn library, so the chain exists and
its truth table was run with one continuous ant.

## The invariant

Write the heading as N=0, E=1, S=2, W=3. A left or right turn changes the heading by plus or
minus one mod 4, so the parity of the heading flips. A step changes x+y by exactly one, so the
parity of x+y flips. Both flip together, so

    (x + y) mod 2  ==  heading mod 2

holds at every state the ant occupies, whatever the cell states are. [proven]

The state the two-row corridor was being asked to reach is the ant at (19,27) heading west.
19+27 = 46, even, and west is 3, odd. The invariant is violated, so no ant that starts legal can
ever be in that state, on any lattice. The corridor was not one gadget short: the target was
never an ant state. [proven]

Two checks. Over 1,200 runs on 300 random lattices from 4 legal starts, 481,200 path states, zero
violations and zero arrivals at (19,27) west. [measured] And over 11,727 corridor configurations
not one odd arrival: 386 four-segment parameter sets arrive only on rows 20, 22, 24, 26, 28, 30
and 32; 641 single-cell edits over x 18 to 38, y 0 to 34 arrive only on rows 12, 26, 28 and 34;
10,700 one-, two- and three-cell additions in the free box x 20 to 24, y 23 to 31 arrive on none.
[measured] The closest the construction comes is a 70-step arrival at (19,26).

## The chaining rule

For a gate entered at (xe, ye) with its input pair's left cell at (x1, r), a chain under a
register written at (9,R) and (10,R) needs

    (xe - x1) + (ye - r)  is odd

[proven] from the invariant plus the register alignment. The five drawn or derived gates sort
into two classes and the sort is not a matter of placement.

| gate | offset | value | chains |
|---|---|---|---|
| drawn AND (left to right) | (-8, +5) | -3 | yes |
| drawn NOT (left to right) | (-9, +6) | -3 | yes |
| mirrored NOT (right to left) | (+10, +6) | 16 | no |
| mirrored OR (right to left) | (+17, +5) | 22 | no |
| rotated 180 NOT (right to left) | (+10, -6) | 4 | no |

The mechanism is readable in the runs. A gate reads its pair-left cell with a vertical heading
exactly when its entry sits on the opposite checkerboard colour from that cell. The drawn NOT
visits (9,0) heading north; the mirrored NOT visits (7,0) heading west. Mirroring the lattice
flips every cell's colour, so it flips the class, and no placement restores it. [measured]

## The chain that computes

The gate the rule asks for is already drawn. It is the drawn left-to-right NOT, placed under the
AND at origin (0,21) and entered from the west at (0,27) heading east. Its input pair, local
(9,0) and (10,0), lands exactly on the AND's register (9,21) and (10,21); its entry satisfies the
rule, 0+27+1 = 28 even, the same class as the AND's run. One continuous ant from (0,5) east, no
hand-placed ant and no phase gadget. [measured]

| in1 in2 | output | steps |
|---|---|---|
| 0 0 | 1 | 292 |
| 0 1 | 1 | 292 |
| 1 0 | 1 | 300 |
| 1 1 | 0 | 364 |

That is NAND. The step counts decompose exactly: the AND to its exit 124, 124, 132, 224, the
corridor 92, the NOT 76, 76, 76, 48. The corridor is 48 to-right cells and 92 steps, east out of
the AND, a descending staircase at x 28 to 29, a west run below the second gate at rows 35 to 36,
a climb at x -1 to -2, and a final east run into the entry. [measured]

So the cost of not drawing a right-to-left gate is a 48-cell, 92-step corridor wrapping the left
side, against zero corridor for a gate fed from the right.

## The entry is not ours to choose

A sweep of every entry one cell off the drawn one, on both right-to-left gates, all input cases:
fourteen entries. A gate computes exactly when xe+ye-x1 is even, where (xe, ye) is its entry and
x1 the left column of its input pair. [measured] The entry's sector is a property of the
lattice's own run, not a choice, so re-entering can never produce the odd value a chain under
the AND needs.

The design change that would satisfy the rule was tried. Read the mirrored NOT's input at local
columns 6 and 7 instead of 7 and 8, which would put its entry at (20,27), legal, and cost one
column of register and no corridor. Run at (17,6) west, it gives constant zero: 76 steps for
input 0 and 76 for input 1, both reading 0 0. [measured] The reason is visible in the drawing:
row 0 of the mirrored NOT is a solid strip, so moving the read one column left leaves the third
cell of that strip in its drawn state and the ant enters a different configuration than the
gate's zero case. The read cannot be relabelled; the body has to be redrawn around it.

## The design space, and where parity sits in it

A full factorial of 2,025 configurations, 3 gate chiralities by pair shift (-1, 0, +1) by entry
offset 5 by 5 by placement offset 3 by 3, each run to the furthest stage it reaches. [measured]

| outcome | configurations |
|---|---|
| body collision | 900 |
| register misaligned | 975 |
| entry unreachable | 146 |
| gate does not compute at that entry | 2 |
| chain computes | 2 |

The sensitivity analysis says parity is neither the only predictor nor the first constraint.
Sobol first-order and total indices on stage depth: gate 0.547 and 0.766, placement row 0.135 and
0.400, placement column 0.030 and 0.152, the rest at or below 0.020. Spearman with stage depth:
gate -0.794, placement row +0.257, everything else under 0.03. Mutual information with stage
depth, where the entropy of the outcome is 1.321 bits: gate 0.690, placement row 0.183,
placement column 0.135. k-means at k = 4 gives 0.400 bits against stage, and the only cluster with
any success is drawn chirality with the placement row aligned. PCA: PC1 is 25.0 per cent and
carries the gate at +0.68 against the stage at -0.71; the other five components sit at
eigenvalue 1.000, the noise floor of a standardised space, so there is one effective dimension.

The entry-cell map is the sharpest of these: 1,188 configurations, two gates by 27 by 22 entry
cells at register-aligned placement. [measured] The drawn NOT has 16 entries where the gate
computes, all 16 with odd (xe-x1)+(ye-r), of which 3 are reachable and 2 chain-compute, at (0,27)
and (1,28). The mirrored NOT has 24 computing entries, 21 of them in the even class the corridor
cannot reach, 0 reachable, 0 chain-computing.

## What this chapter does not establish

It does not produce a right-to-left gate drawn to the rule. That remains a design job with a
one-line test, and it would remove the 92-step corridor per row. [open] It also does not claim
that the two-row chain is the only chain: it is the one that runs with a continuous ant, and
chapter 12 stacks it.

## Reproduction

Message ids: 1a275aac6eda6398 (the accumulator package, whose `chain_verify.py` is the only place
the chain is reproduced), 1a27527d48f4da59 (the invariant, the placement impossibility, the
corridor re-explanations), 1a27528ed06d0756 (the fourteen-entry sweep and the re-cut attempt),
1a2756c1dce341dc (the analysis behind the chain, the design space and the entry-cell map).
Archives: `antmachine.zip` in 1a275aac6eda6398, which carries `chain_verify.py`, `antlib.py`,
`machine.py`, `design.py`, `obstruction.py` and their logs; the attachments of 1a275aac6eda6398
also carry `machine_stats.txt`, `pca_output.txt`, `tables_sobol_morris.txt` and
`tables_mi_kmeans.txt` loose.
Commands: `python3 chain_verify.py` inside `antmachine.zip` reproduces 292/292/300/364 and the
step decomposition; `python3 design.py` and `python3 obstruction.py` regenerate the design-space
tables and the ceiling counts.
Where the numbers appear: `chain.log` in that package (the four NAND totals and the decomposition),
`machine_stats.txt` (the accumulator table), `design.log` (the 2,025-configuration design space),
`obstruction.log` (the ceiling), and note 01 sections 1.13 and 1.14 of the project notes.
Two notes on this block. The three analysis scripts and `chainlib.py` that earlier drafts of this
chapter named do not exist in any package; `chain_verify.py` in `antmachine.zip` is what runs.
And the script prints arrival counts, 123/123/131/223 and 75/75/75/47, under a header that says
steps to exit; the published 292 is the departure convention, 124 + 92 + 76.


# 10 The column tape

<p align="center">
  <img src="assets/chapters/ch10.jpg" alt="Chapter 10: The column tape — Stratum Research Group" width="720" />
</p>

This chapter establishes the first machine that moves a value: four Copy gates stacked into a
column, five registers, one continuous ant. It also establishes what the machine costs, which is
the lattice itself. After one pass there is no wire left to walk back on.

## The machine

Five registers, four gates, three hops. A bit written into register one arrives at register five
in 834 steps if it is a 0 and 978 if it is a 1. [measured] That is 278 and 326 steps per hop. A
gate costs 108 steps for a 0 and 144 for a 1; a corridor costs about two steps per cell, 91, 182
and 130 for the three links.

The lattice is 513 drawn cells: 304 gate body, 199 corridor, 10 register, in a bounding box 55 by
95 positions. It is a column and not a row because Copy writes its copy 21 rows below the
register it reads, so each position stacks under the last. The paper's own Figure 9 runs its rows
sideways, but it carries each output down through Cross gates and vertical paths, and no Cross
gate had been extracted when this was built (chapter 11 extracts it and shows the sideways route
still does not exist).

## The read is destructive, and not cleanly

After a pass, a position that held a 1 is left as (0,0) and a position that held a 0 is left as
(1,0). [measured] A mixed pair reads its left cell, so a 0 position reads back as a 1 on a later
pass. The tape moves the bit; it does not leave the tape clean behind it. That is the flip
theorem of chapter 14 seen from the tape's side, and it is why a second pass is not a re-read.

## The return pass, and why it cannot be made to work

One pass consumes the lattice. Of the 513 cells, 389 are left flipped after a 0, which is 75.8
per cent, and 411 after a 1, which is 80.1 per cent, including every corridor cell, 199 of 199,
and 184 of the 304 gate body cells. [measured]

So there is no wire left to walk back on and no intact gate to walk through. The cost of avoiding
that is re-initialising the full 513 cells, and a second lane for the return does not help,
because the gate bodies are consumed too. This is the same one-shot behaviour as the rest of the
construction: the ant's single trajectory is the computation. [measured]

## Four positions, not five

Five gates need four corridors. The search finds three and no route for the fourth inside the
region that avoids the gates and the corridors already placed, so four positions is what the
machine delivers. [bound] The bound is the search region and the placement rule, not a proof that
no fifth corridor exists anywhere.

## Provenance of the rebuild

The scripts for this run were rebuilt from the record, because the working directory was empty
when the run started. The gate numbers are the check that the rebuild is faithful: AND
124/124/132/224, NOT 76/48 and Copy 108/144 all reproduce the figures in chapter 8. [measured]
That is a weaker provenance than a continuous repository and it is stated here rather than buried:
the numbers are right, and the code that produced them was reconstructed from the emails that
quoted the earlier runs.

## What this chapter does not establish

It does not establish a tape that can be read twice. Chapter 20 shows the only structure in this
work that restores what it read, and it is not built from gates. It also does not establish the
cost of a longer tape: the measurement sweep runs from two to six positions and only four deliver
cleanly.

## Reproduction

Message ids: 1a2757b1675bf6b3 (the tape package), with the chain it rests on in 1a2756c1dce341dc.
Archive: the attachments of 1a2757b1675bf6b3, which carry lab.py, copygate.py, tape.py, measure.py,
verify.py, returns.py, dump.py, diag5.py, tests.py, run_all.sh, report.txt, analysis.txt,
layout.txt, lattice.json and the run logs.
Commands: `sh run_all.sh` regenerates every number, every log and the layout; no randomness is used
anywhere, so there are no seeds. `python3 tape.py` runs the machine for a given K, with K = 4 the log tape_K4.log and K = 5 the
failed five-position case, and `python3 returns.py` runs the return pass.
Where the numbers appear: report.txt (513 cells and their split, 834 and 978 steps, 278 and 326
per hop), analysis.txt (the measurement sweep from two to six positions), layout.txt (the ASCII
layout) and lattice.json (the drawn cells).


# 11 The Cross gate, and the sideways tape that does not exist

<p align="center">
  <img src="assets/chapters/ch11.jpg" alt="Chapter 11: The Cross gate, and the sideways tape that does not exist — Stratum Research Group" width="720" />
</p>

This chapter establishes the last gate the paper draws, and closes the route it was extracted to
open. The Cross gate works and crosses cleanly. A sideways tape built from it does not exist, and
the reason is geometry rather than implementation.

## The gate

Read from the vector content of page 8: 289 to-right cells on a 50 by 37 lattice, pitch 3.5973 by
3.5921 points fitted from the drawn grid lines. [measured]

| in1 in2 | out1 out2 | steps |
|---|---|---|
| 0 0 | 0 0 | 252 |
| 0 1 | 0 1 | 900 |
| 1 0 | 1 0 | 1,324 |
| 1 1 | 1 1 | 1,860 |

out1 equals in1 and out2 equals in2, and the wires swap sides: input 1 at columns 8 and 9 arrives
at output 1 at columns 36 and 37, input 2 at 36 and 37 arrives at output 2 back at 8 and 9.

There is no interference. Each output is delivered whichever way the other input is set, and with
both set the ant visits all four output cells in one 1,860-step trajectory. The two crossings share
112 steps of route, where the separate costs would sum to 1,972. [measured]

The ten lettered boxes on the drawing are labels, not hidden gate cells. Stamping the Figure 5
sub-gate patterns into them breaks the gate, with 3 of the 4 input pairs reaching the exit and the
outputs wrong, while the drawn cells alone pass all four. [measured]

## The sideways tape, and the three layouts that fail

Three layouts were built and measured. None carries a bit sideways. [measured]

Three Copy gates side by side on one row: 264 cells, the ant walks all three in 396 and 432 steps,
and gates two and three read their own empty registers because nothing writes them.

Copy into Cross into Copy: 549 cells, the gates and the Cross overlap in three cells, and the bit
never arrives, at 4,646 and 12,323 steps, with the second gate never written.

The reason is geometry. A Copy gate writes its copy 21 rows below its input and one column to the
right, so the only chain that exists is the column tape of chapter 10. The Cross is worse for
chaining, not better: its output port sits on row 31 of a 37-row body, so a gate placed on the port
collides with the Cross, and a gate placed clear of it is not on the port.

## What the Cross costs to use

The Cross is single use on the same terms as the Copy. After inputs 00, 82 of its 289 cells are
left flipped, which is 28.4 per cent; after 11, 194, which is 67.1 per cent. A second pass does not
reach the exit and delivers neither output. [measured]

## The analysis

Sixty-six layout variants, with consumption as the outcome. [measured] Consumption is set by
corridor length rather than by gate count: spacing has a first-order Sobol index of 0.935 with a
total effect of 0.050, gate count a total effect of 0.942 with a first order of 0.043, corridor row
a total effect of 0.993 with a first order of 0.007. Mutual information with the outcome puts
spacing at 1.482 bits of 2.581. k-means separates layout families and not the outcome, 0.068 bits.
PC3, at 12.7 per cent, is the only component carrying the outcome, loading -0.62 against spacing
at -0.59.

Read as a design instruction: the thing to shorten is the corridor, and the thing that cannot be
shortened is the port.

## What this closes, and what it leaves

The Cross was the named missing organ and it is now in hand. It does not unblock a sideways tape.
That needs a gate that writes its copy to the side, on the same row, with its output port on its
boundary, and no gate in this paper does that. [open] What was measured here says what such a gate
has to satisfy: entry on the opposite checkerboard colour from its pair-left cell, which is the
chaining rule of chapter 9, output port on the boundary, and the data path advancing in x.

## Reproduction

Message ids: 1a2758770029b7d7 (the Cross gate, the three layouts, the consumption counts and the
66-variant analysis), with the Copy geometry it depends on in 1a2757b1675bf6b3.
Archive: cross_package.zip, attached to 1a2758770029b7d7, with every script, every log, the
extracted cells and labels, the layout map and the stage-one tape scripts; loose, report.txt,
pca_output.txt, tables_sobol_morris.txt and tables_mi_kmeans.txt.
Commands: section 7 of report.txt gives the exact command for each run; `sh run_all.sh` in the zip
regenerates the package. The only randomness is the analysis, seed 20261214.

The package does not run as shipped, and the repair is two lines. `cross.py` and `verify_cross.py`
hardcode the author's paths, `sys.path.insert(0, '/downloads/work/tape')` and the loads of
`/downloads/work/cross/fig7.json` and `gadgets.json`. Both directories are in the zip, so pointing
those paths at the package's own `tape/` and `cross/` directories is the whole fix, and nothing else
needs changing. With that repair `verify_cross.py` reproduces the truth table exactly: 252, 900,
1,324 and 1,860 steps for the four input pairs, both identity checks true, every case exits, and the
interference check reports the 1,972 the report predicts against the 1,860 measured. [measured]
Where the numbers appear: report.txt sections 2 to 6 (the truth table, the layouts, the
consumption, the analysis).


# 12 The accumulator

<p align="center">
  <img src="assets/chapters/ch12.jpg" alt="Chapter 12: The accumulator — Stratum Research Group" width="720" />
</p>

This chapter establishes a machine that computes. A k-stage accumulator was built from the drawn
gates, stacked, routed and run with one continuous ant, and its whole truth table was executed on
the lattice rather than at gate level.

## The architecture

Each stage is the AND gate with a fresh input on its second register, followed by the NOT, stacked
so the running value flows down the chain. The machine computes

    v_i = NAND(v_(i-1), a_(i+1))

so the value that comes out of the last stage is a read-once NAND fold over the inputs. One
continuous ant enters the top gate and walks the whole machine in a single pass. [measured]

| k | inputs | gates | corridors | corridor cells | lattice cells | steps | rows correct |
|---|---|---|---|---|---|---|---|
| 2 | 3 | 4 | 3 | 261 | 583 | 942 | 8 of 8 |
| 3 | 4 | 6 | 5 | 620 | 1,103 | 1,876 | 16 of 16 |
| 4 | 5 | 8 | 7 | 1,127 | 1,771 | 3,106 | 32 of 32 |
| 5 | 6 | 10 | 9 | 1,782 | 2,587 | 4,632 | 64 of 64 |
| 6 | 7 | 12 | 11 | 2,585 | 3,551 | 6,454 | 128 of 128 |

That is 248 truth-table rows, every one a run of the real ant on the real lattice. [measured]
Nothing here is simulated at gate level: a row is correct when the ant's own exit state matches
the function.

The two-gate NAND chain of chapter 9 was rebuilt independently from the emailed gate files and
reproduces 292, 292, 300 and 364 exactly, which is the check that the rebuild is faithful.
[measured] That check matters because the machine is built from the chain, so an error in the
chain would be invisible in the accumulator's own totals.

## What the wiring costs

The design space was run as a full factorial over four wiring parameters, 60 configurations, each
built and run. [measured] Horizontal room for the corridors carries almost all of the outcome:
Sobol first-order index 0.974 on ant steps, corridor depth 0.021, reservations and vertical room
0.000. Morris on the same grid: room has a mean elementary effect of +8.0, a mean absolute effect
of 8.0 and a standard deviation of 13.9, and everything else is zero. Mutual information with the
outcome is 0.26 bits for room and 0.52 bits for corridor depth. k-means at k = 4 separates on room
and depth, with 0.816 bits against the step count.

PCA is reported in its own file, and on a balanced factorial the factors are orthogonal, so the
components are the factors and the useful output is the outcome loading per factor rather than a
reduction. The chapter says that rather than dressing the PCA up as a discovery.

## What this chapter does not establish

It does not establish an adder, and chapter 14 proves one cannot be built from these gates. It
does not extend the accumulator beyond six stages: the six-stage machine is 3,551 cells and the
cost grows faster than the stage count, which is why the programmable fold of chapter 13 is the
form that was pushed to eight stages.

## Reproduction

Message ids: 1a275aac6eda6398 (the accumulator and the adder obstruction), with the chain rebuild
check in the same message.
Archive: the attachments of 1a275aac6eda6398, which carry antlib.py, machine.py, obstruction.py,
design.py, run_all.sh, report.txt, machine_stats.txt, pca_output.txt,
tables_sobol_morris.txt and tables_mi_kmeans.txt, plus antmachine.zip.
Commands: `sh run_all.sh` regenerates every number and log in the package.
Where the numbers appear: report.txt section 2.2 (the k = 2 to 6 table), section 2.3 (per-stage
cost at k = 6), section 4 (the design space and the analytic toolkit).


# 13 The programmable fold

<p align="center">
  <img src="assets/chapters/ch13.jpg" alt="Chapter 13: The programmable fold — Stratum Research Group" width="720" />
</p>

This chapter establishes that the machine can be programmed rather than wired. Each stage's NOT is
present or absent, so a stage computes NAND of the running value with its fresh input, or AND. A
program of length k therefore gives one of 2^k read-once formulas over k+1 inputs in a fixed input
order, and six programs were built, routed and run.

## The programs

| program | gates | lattice cells | steps | rows correct |
|---|---|---|---|---|
| AAAA | 4 | 777 | 1,078 | 32 of 32 |
| NNNN | 8 | 1,771 | 3,106 | 32 of 32 |
| ANAN | 6 | 1,231 | 2,002 | 32 of 32 |
| NANA | 6 | 1,205 | 1,958 | 32 of 32 |
| AANN | 6 | 1,249 | 2,038 | 32 of 32 |
| NNAN | 7 | 1,469 | 2,490 | 32 of 32 |

[measured] AAAA is the AND of all five inputs; NNNN is the NAND fold, which is the accumulator of
chapter 12 at the same arity.

The pitch differs by program, 33 rows for a NAND stage and 21 for an AND stage, so each program is
its own lattice rather than a re-routing of one. That is the price of programmability here: the
program decides the geometry, so a program change means a rebuild, not a reload.

## Seven and eight stages

The fold was pushed past the accumulator's six. At seven stages 256 of 256 rows are correct in
8,572 steps; at eight stages 512 of 512 in 10,986 steps. [measured] Routing holds to ten stages.
Across all the sizes run, 1,016 truth-table rows were executed, every one a run of the real ant.

## What programming costs, and saves

Dropping a NOT saves 2 gates, about 500 lattice cells and about 1,100 steps at four stages.
[measured] That is the same accounting that makes the fold cheaper than the fixed accumulator at
equal arity, and it is why the fold is the form that was extended.

## What this chapter does not establish

It does not establish a general-purpose machine. The set of reachable functions is fixed by the
input order and by the read-once structure, and chapter 14 states it exactly: at most 2^(n-1)
functions of n inputs, which is 8 of 65,536 at four inputs. The program selects among those; it
cannot leave them.

## Reproduction

Message ids: 1a275ab4c929f306 (fan-out impossible, the fold programmable, six programs) and
1a275ad18fb60546 (the theorem, and the seven- and eight-stage runs).
Archive: the attachments of both messages, which carry fanout.py, program.py and fanout2.py with
their logs, report.txt, and antmachine.zip, the complete package at each run.
Commands: `python3 program.py` builds and runs a program given as a string of A and N;
`sh run_all.sh` in the zip regenerates the package.
Where the numbers appear: program.txt and program.log for the six programs; report.txt in
1a275ad18fb60546 for the seven- and eight-stage counts, the 8,572 and 10,986 steps, and the 1,016
rows in total.


# 14 The ceiling

<p align="center">
  <img src="assets/chapters/ch14.jpg" alt="Chapter 14: The ceiling — Stratum Research Group" width="720" />
</p>

This chapter states the ceiling that bounds everything built in Parts II and III, and gives the
four closures that establish it. Three of the four are measured counts over every case in their
class. The fourth is a bounded search, and it is labelled as a bound throughout.

## The theorem

A value in a register pair is destroyed where it is read. The ant flips every cell it visits, so
reading a pair is a write to it. No arrangement of gates avoids that. [proven]

The scope is stated with the theorem because it is easy to over-read. This is a theorem about
single-ant lattices. A second ant carrying a value does not have to read it in place, so multi-ant
work is not covered, and nothing here is a claim about all ant machines. Chapter 15 takes the
multi-ant case and finds that it does not break the ceiling either, but for a different reason.

## Closure 1: one consumer per register

Four placements read a given pair, and every pair of them shares cells, the smallest overlap being
18 cells. So a Copy that duplicates a value takes the one slot in which the original could be
read. [measured]

The check is direct. Chain a second Copy under the first, its input pair being exactly the first
one's output pair. The second Copy copies correctly in both cases, and afterwards the first
Copy's output register holds no bit at all: it reads (1,0) for an input of 0 and (0,0) for an
input of 1. [measured] The pair is not even self-consistent. The other natural placement, a second
Copy at (0,21), fails differently: its left input cell is its own body cell, fixed to-right, so it
reads a constant 1 and copies correctly only when the value is 1, and no corridor exists for that
placement because the two bodies are adjacent.

So a chain of Copies is a delay line, not a fan-out. The value is in one place at a time and it
moves.

## Closure 2: no lattice hosts both producers of one gate's two inputs

A gate's two input registers are 8 columns apart and the narrowest body is 18 columns wide. All
nine producer combinations for the consumer AND were placed and compared, and the smallest number
of cells two producers disagree about is 35. [measured]

So every gate's second input must be a fresh primary. That is what makes the machine read-once:
a value cannot arrive at a gate twice.

## Closure 3: no gate writes two registers from one input

AND, NOT and Copy each write one output from one input. Cross writes two, but from two different
inputs whose registers are 28 columns apart, so one pair cannot feed both. [measured]

The drawn Copy writes its output at steps 92 and 93 of 144 and leaves at 144, so 51 steps are
unused: the walk is short of a second write region, not of room. That is what a fan-out gate would
have to supply, and it gives a search a target: one input pair, two output pairs at least 22
columns or 22 rows apart so two consumers do not collide, both written on the same walk. The
natural target is a Copy writing a second copy at input plus (1,42) or input plus (23,21).
[open]

## Closure 4: the collar, and its bound

A library invariant: for every register pair of every gate, the two cells directly above the pair
and the two directly below must be free of body. Every drawn gate fails it, each by exactly two
body cells, and removing them destroys the gate. [measured] AND no longer completes on input pair
1,1, running 40,000 steps without reaching the exit; NOT still completes but flips its output for
input 0 and doubles its steps; Copy still completes but goes from 144 steps to 1,384 and changes
an output.

So the collar cannot be patched into the drawn gates, and a collared gate has to be drawn with it.
A search for a collared AND drawn from scratch enumerated bodies as self-avoiding walks from the
entry in a 9 by 9 box up to length 18, and ran every survivor on the real ant for all four input
pairs: 3,215 walks, 432 collar-compliant, 68 that reach both input registers, none that computes
conjunction on all four pairs. [bound]

The bound is exactly this: walk-defined bodies, this interface, this box, length 18. It is not a
proof that no collared AND exists, and it is not quoted as one. A design that needs fan-out should
re-run the search at the size it needs.

## The function class

Reachable: every read-once AND/NAND fold in the fixed input order, at most 2^(n-1) functions of n
inputs, which for four inputs is at most 8 of 65,536. [proven] Not reachable: XOR, OR, parity,
majority, addition, comparison.

The adder is the case that makes the ceiling concrete. It needs each input twice, so no half
adder, no full adder and no two-bit adder can be built from these gates, and the Copy gate and the
Cross gate do not rescue it. [proven] The count behind that is closure 1 and closure 2: a register
can be read by exactly one gate, and a gate's second input must be a fresh primary.

## What this chapter does not establish

It does not claim the ceiling holds for other gate libraries, other lattices, or multi-ant
designs. It does not claim a collared AND does not exist; that is a bound at a stated search size.
And it does not claim the four closures are independent: closure 3 is the constructive face of
closure 1, and a fan-out gate would satisfy both or neither.

## Reproduction

Message ids: 1a275aac6eda6398 (closures 1 and 2, and the adder), 1a275ab4c929f306 (fan-out
impossible, and the specification a fan-out gate would need), 1a275ad18fb60546 (the theorem and
its scope), 1a275bcd237a5135 (closure 4 and the bounded search).
Archive: the attachments of those four messages; obstruction.py and fanout.py carry the counts,
fanout2.py the theorem's two placements, collared_and.py the search with its log, and
antmachine.zip the complete package.
Commands: `python3 obstruction.py` reproduces the 18-cell overlap and the 35-cell disagreement;
`python3 fanout.py` reproduces the four-closure table; `python3 fanout2.py` the two Copy
placements; `python3 collared_and.py` the 3,215 walks, run with `sh run_all.sh` for the log.
Where the numbers appear: report.txt section 3 (the adder), the fan-out addendum's own tables, the
theorem report's evidence section, and addendum3.txt for the collar search and its bound.


# 15 Many ants

<p align="center">
  <img src="assets/chapters/ch15.jpg" alt="Chapter 15: Many ants — Stratum Research Group" width="720" />
</p>

This chapter establishes what a second ant can and cannot do on the same lattice. It does not
break the ceiling of chapter 14, and the reason it does not is worth the chapter: the same flip
that makes a read destructive is what limits what a second ant can carry away.

## Disjoint machines are exactly independent

Two machines on one lattice, five interleavings of the two ants, all eight truth-table rows
identical to the single-ant runs, with a speed-up of 2.00 times on identical machines. [measured]
No interference is measurable when the regions are disjoint.

Interference appears only where cells are shared. Twelve of twelve probes turned as the state the
first ant left behind predicted: the second ant reads the first ant's write, and that is the whole
of the interaction. [measured]

## The rendezvous is schedule-dependent

A rendezvous is correct only when the reader is the writer's immediate successor: 11 of 22 visit
sequences. Every intervening visit silently complements the value. [measured] The value survives
one visit and inverts on each extra one, so a rendezvous protocol cannot be written without
controlling visit order.

## The carry ant as a reader, and as a carrier

As a reader it works. It reaches a register from outside the finished machine and reads it on all
eight rows, deterministically the complement, because the gate consumed it first. The cost is 494
cells and about 500 steps, against 124 steps to exit for the gate. [measured]

As a carrier it does not work. At every register tested, one of the two bits turns the carry ant
into a gate body: at the first AND's output both bits do, at the machine's output one does. So the
read-once ceiling is not broken; it becomes value-asymmetric. [measured]

The census is over every register of the k = 2 machine at every arrival heading, 40 pairs:
carryable for both bits 0, for one bit 28, dead ends 12. The drawn gates embed the register pair
at the body edge, so no register in this library carries both bits.

The condition is checkable without running anything. A register cell can be read and carried away
if and only if an ant-legal route reaches it and the cell the ant steps into after its turn is
free, where the turn is fixed by the bit and the arrival heading. Since the step is perpendicular
to the heading, both cells perpendicular to the arrival heading must be free of gate bodies and
live registers. One free means one bit escapes and the other traps the ant; none means a dead end.

## What the carry ant is for

It is cheaper than the only working alternative, a second pass over the machine: 1.9 to 1 at two
stages and 6.2 to 1 at four, because the second pass pays for the whole stack again, 942 steps at
k = 2 and 3,106 at k = 4, while the carry ant pays for one route. [measured] The scope is one ant
per carried value, one bit per register at most, and the complement when the gate read first, so
the receiver needs an inversion.

## Two ants per register

The pair read identifies the register's value in every configuration that can be built, 18 of 18,
but by counting carriers rather than by what they carry. For the value that escapes, both ants
leave: the first carrying the register's own value, the second its complement. For the other value
nothing leaves. [measured]

The form that would give a carrier for both values cannot be built with two ants: it needs both
ants on the same approach cell, and the first ant's visit flips that cell, so the second is turned
away there. 0 of 36 configurations give exactly one escape, and over the whole four-cell geometry
the exactly-one form is reachable in 0 of 512 cases. [measured]

Two supporting counts. 26 of 68 register-and-heading pairs are arrival headings at all; the other
42 have the cell the ant must come from inside a gate body. And a corridor is a parity device: a
second ant sent down the same route arrived 0 of 14 times, so two carriers need two disjoint
corridors, and 4 of the 7 k = 2 registers can host a pair.

## Dual rail does not rescue it

No register pair is a dual-rail pair: 0 of 10 hold a complementary pair on every row. What the
pair read delivers is exactly a dual-rail pair for the escaping value, 18 of 18. But the
register's value is set upstream by the machine, not by the consumer, so a dual-rail circuit works
on the rows where the register holds the escapable value and delivers nothing on the others. Dual
rail moves the defect from polarity to availability and leaves it there. [measured]

## The pair bank, and the stray ant

The bank of carriers fails twice over. Once its corridors are made mutually disjoint it holds only
2 of 7 registers, and neither pair read correctly. A carrier that has read its register keeps
walking and flips other carriers' route cells: 153 of 171 and 162 of 295 cells of each pair's own
corridors were flipped by the other pair's ants. Running each pair alone inside the bank also
failed, so there is a second cause not isolated. [open]

The bank failure itself was two things, both measured. The installed routes were sound: with all
four corridors in place and no ant run, 0 of 466 corridor cells were in the wrong state, and every
ant arrives when run on its own. One flipped route cell is enough to lose the second ant, and at
the other register no route cell was disturbed and the second ant still read the wrong value,
because its corridor is 23 cells shorter, so it arrives 23 ticks after the first ant's read and by
then the first ant has come back and flipped the register again.

The deflected second ant is not deleted. In all 14 used-corridor trials it turns away at its first
step, then re-enters the machine, touching gate-body and register cells and flipping both, and all
14 show a sustained 104-step highway signature in the final 416 steps of a 50,000-step run, with
nonzero drift. [measured] By the cutoff the ants were still changing the machine. That is evidence
of a sustained highway, not a proof of eventual fate. A second ant on the same lattice is a write
hazard to the machine, not harmless drift.

## Reproduction

Message ids: 1a275ba6c85021bd (the multi-ant lattice: independence, interference, rendezvous, the
carry ant and the rule set), 1a275bb99e2c763e (the carry condition and the role junction body),
1a275bc2494a7157 (the collar as a library invariant, shared with chapter 14), 1a275d0aeb676771
(two ants per register), 1a275d3afaf5a8d2 (the approach cell, dual rail and the pair bank),
1a275d918755d0e2 (the deflected second ant).
Archives: multiant.zip with multiant.py, rules.py, rules3.py, interfere.py, rendezvous.py,
carry.py, carry_geo.py, design_rules.py and their logs; the pair-read package with pairread.py,
pairroute.py, pairlib.py, toolkit.py and the JSON rows; the approach package with approach.py and
dualbank.py.
Commands: `sh run_all.sh` in each package regenerates every log and table; the pair-read package
runs `python3 pairread.py` and `python3 pairroute.py`.
Where the numbers appear: report.txt, the loose attachment of 1a275ba6c85021bd, sections 3 to 9; the pair-read report for the 18 of 18,
0 of 36, 0 of 512 and 26 of 68; report2.txt for dual rail and the bank; the stray-ant message for
the 14 trials and the table of endpoints.


# 16 The machine lifted: three dimensions

<p align="center">
  <img src="assets/chapters/ch16.jpg" alt="Chapter 16: The machine lifted: three dimensions — Stratum Research Group" width="720" />
</p>

This chapter establishes what happens to the machine when the lattice gains a dimension. The short
answer is that the drawn gates cannot be lifted, that a different rule can carry a two-layer NAND,
and that the ceiling comes with them unchanged.

## The obstruction, exhaustive over every three-dimensional rule

All 576 three-dimensional rules were run on the drawn AND and NOT bodies. Exactly one rule
reproduces the drawn AND gate 4 of 4, and it is the exact lift of Langton's rule: rank 2, and it
never leaves its plane. [measured] Of the 96 rules that are both rank 3 and carry the parity
invariant of chapter 5, none completes a single row of the drawn gate; the walk leaves the plane
at a median of step 2. No rule both runs a drawn gate and climbs a layer.

So the gate set and the spare layer are mutually exclusive, and that is measured over the whole
rule space rather than argued from one example.

## The mechanism that does work

The reusable part is a clock. Colour 0 rolls the ant's frame 90 degrees about its own heading and
steps straight; colour 1 turns the ant to heading-cross-up. What a turn cell does then depends on
the roll phase the ant is in: phase 0 turns it to -y, phase 1 climbs, phase 2 turns it to +y, phase
3 descends. The wire is a clock with period 4, and the phase is the design variable. Every gadget
is a placement against that clock. [measured]

With that mechanism a machine was built: two bits read on two layers, one continuous ant, NAND,
four rows out of four, in three lattice cells and 22 steps. Bit a on layer 0 decides the lane, the
ant climbs a two-cell ladder, the high lane crosses over six cells the low lane consumed, and bit
b is read on the spare layer and decides the exit. [measured]

| in a, in b | end state |
|---|---|
| 0, 0 | (22, 0, 0) |
| 0, 1 | (22, 0, 0) |
| 1, 0 | (-11, 0, 1) |
| 1, 1 | (3, 14, 1) |

## What a second pass does, and what a crossing costs

Along the consumed wire the second pass fails: pass one ends at (8,0,0) heading +x, the second pass
ends at (0,-8,0) heading -y. On the spare layer the second pass reproduces the first exactly,
position and heading, after the low lane is spent. [measured]

A bridge over a span of 4, 8, 12 or 16 cells costs 8, 12, 16 or 20 steps and three cells, an
overhead of four steps and three cells independent of the span, when the span's parity suits the
clock. When it does not, the same crossing costs ten steps and seven cells. A ladder up costs two
cells and two steps. [measured]

The limit is measured rather than argued. Unblocked crossings in 128 of 128 design configurations.
A forward crossing over a region already consumed in 0 of 128, and in none of the spot checks out
to 32 steps. The crossings that work run backwards over the region, which is what the machine's
high lane does. [bound] If a forward crossing exists it needs a longer trajectory than the search
covered.

The design space was 256 configurations, five factors, full factorial: rule, span, height, phase
and whether the region is already consumed, seed 20261214. Every outcome loads on the consumed
component and nothing else: found -1.000, steps -0.929, cells -0.864, overhead -0.857. [measured]

## Gates for a climbing rule

Rule (4,9): colour 0 rolls the frame 90 degrees about the heading and steps straight, colour 1
turns the heading to heading-cross-up, rank 3, parity invariant present. The clock is the number of
colour-0 cells read mod 4.

AND at two cells, (1,10) and (2,10), in a 16 by 11 box, entry (0,5) east, inputs at (2,5) and
(2,6): (0,0), (0,1) and (1,0) leave east at row 5, and (1,1) leaves west at row 6. NOT at four
cells, (2,3), (2,8), (3,3) and (3,8): input 0 leaves east at row 5, input 1 leaves west at row 6.
[measured] All four rows run on the real ant.

The mechanism is the finding: the gate is a bounce. Input 1 turns the ant down a dead end, two
cells bounce it back onto the entry row, and it resumes east; input 2 turns it west so it leaves
out of the input side. The value that comes out as 1 is the one that comes back towards the reader.
The drawn AND's forward geometry is not what a rank 3 rule supports, and that is the price of the
spare layer.

The bounds are worth stating because they are what makes the negative usable. One-trajectory
enumeration: 5,794 patterns over 155,173 states. Depth-first with free cells over all 56 exit
ports: 1,956,360 nodes, 2,578 patterns, 71 ANDs, 88 NOTs, none with both outputs forward. Design
space of 36 configurations over rule, width and input spacing: AND exists only for the two rules
whose colour 1 is heading-cross-up, and only at odd input spacing, because an even spacing puts the
second input at a phase where a 1 climbs instead of turning. [bound]

The chain from a bounce AND into a mirrored NOT was built and does not verify: fourteen corridor
offsets, all giving the AND's own answer with the NOT contributing nothing, because the AND's
answer is positional and the NOT's input is a cell colour. No corridor converts one into the
other. [measured]

## The three-colour mixed lattice

One rotation per colour from the 24 proper rotations of the lattice frame, plus a colour successor,
gives 13,824 rules, every one enumerated. The successor is 0 to 1, 1 to 0, 2 to 2, the minimum
choice that keeps the drawn gates intact and makes the third colour a stable organ a gate never
writes. [measured]

Two filters. All 576 two-colour pairs were run as three-dimensional rules on the drawn AND and NOT
bodies, all four input pairs each: exactly one pair reproduces both gates, and it is (10,9),
Langton's rule lifted, so 24 of the 13,824 rules have a two-colour restriction that runs the drawn
gates unchanged. All 24 pass the second filter, and the reason matters: the drawn gates write
their answer into the output register, so their output is a colour, which is what the next gate
reads. The bounce gates emit a lane, and a lane is not something a gate can read, which is exactly
why that chain failed.

Of the 24 rules, 8 have a third colour that climbs from all four gate poses, 16 have one that
stays flat, and none are mixed. One colour cannot be both the ramp and the level.

The ramp was reported as impossible from the gate's exit pose, and that was wrong. [measured] The
earlier negative took the forbidden set to be every cell the ant reads over a 600-step run, which
includes the cells it wanders over after it leaves the gate, and that is exactly where a ramp has
to sit. With the set taken correctly, as the cells read inside the gate up to the moment it leaves,
there are 14,958 placements of a two-cell colour-2 ramp that stay off every cell the gate reads,
from the pose the gate actually leaves from, (28,5,0) heading east with the up axis at +z, the same
for all four input rows. The smallest is a vertical pair at (28,3,0) and (28,3,1), and it delivers
the ant to (29,3,1) heading east with the up axis still at +z, which is the gate's own entry pose.
So the copy on the spare layer is the gate translated, not mirrored, and the third colour does its
job.

Where it bites now is a different place. The machine was built and every row reaches the spare
layer, at steps 285 to 385. The copy does not compute: its output register stays (0,0) on all four
rows, because the ant descends back through the spare layer. The ramp's top cell sits on layer 1
right beside the cell the ant lands on, and the landing cell is the copy's entry cell, so the copy's
ant reads the ramp on its way in and falls through. Of 400 ramps tried, each run on all four input
pairs, none satisfies both placements. [measured]

So the obstruction is not the climb, not the exit pose, and not the existence of a ramp. It is that
a ramp which delivers the ant in the gate's entry pose leaves its own top cell in the copy's way.
What is missing is a corridor on the spare layer between the ramp's top and the copy's entry, and
on that layer both colour 0 and colour 1 turn the ant, so the corridor has to be a designed
staircase rather than empty space. [open]

## The ceiling does not move

The stack is a read-once machine with the same ceiling as the two-dimensional one, at most 2^(n-1)
functions of n inputs. It does not lift the ceiling. What it changes is where a later stage can
sit: beyond an earlier stage's consumed footprint, on a fresh layer, for three cells per crossing.
[proven] from the same closures, with the layer counted as a resource rather than a way around the
flip.

## Reproduction

Message ids: 1a27580ea15460b3 (the 3D and 4D battery), 1a275ba8b45c2324 (the 3D stack),
1a275cc165b6148c (gates for a climbing rule), 1a275ddc51ddbc96 (the three-colour mixed lattice),
1a275e3e845ba282 (the ramp correction and the copy failure).
Archives: langton_hd_battery_2026-12-14.zip with six scripts, run_all.sh, one log per run and the
JSON results; the 3D stack and climbing-rule packages attached to their messages;
three-colour-lattice.zip with out_three.json, out_offpath.json, out_machine3.json and
report_three_colour.txt.
Commands: `sh run_all.sh` in the battery package runs the census and the 4D sample in about three
minutes (numpy and scipy); the mixed lattice's own commands are in
report_three_colour.txt section 8, `python3 s8_obstruction.py`, `python3 s9b_offpath.py`,
`python3 s9c_machine.py`.
Where the numbers appear: REPORT.md in the battery package (576 rules, 160 secretly lower
dimensional, the 96 rank-3 parity rules); the stack report (3 cells, 22 steps, the crossing costs);
the climbing-rule report (5,794 patterns, 1,956,360 nodes); report_three_colour.txt (13,824 rules,
24 that run the gates, 8 that climb) and the ramp correction email for the 14,958 and the 0 of 400.


# 17 What a tape has to do

<p align="center">
  <img src="assets/chapters/ch17.jpg" alt="Chapter 17: What a tape has to do — Stratum Research Group" width="720" />
</p>

This chapter sets up the three parts' worth of tape results by fixing what a tape is for. A tape
has to hold a value, be read, and be restored, and this work built three things that do those jobs
to different degrees. Naming the three here means the later chapters can be read against a
standard rather than as a list of gadgets.

## The three jobs

Hold. A cell or a group of cells has to be able to carry one of at least two values and be
distinguishable from an empty cell.

Read. Something has to get the value out, and the reader has to be part of the machine rather than
an outside observer, because an outside observer is not available on this substrate.

Restore. After the read, the tape has to be usable again, either because the read left it alone or
because something puts it back.

## The three candidates

| tape | holds | read | restore | cost |
|---|---|---|---|---|
| register pair | one bit in two cells | the gate that visits it | no: the visit flips it | 2 cells, 1 read |
| 2^N tree | N bits in a leaf address | a write-back cell that is left alone | yes, the read is non-destructive | 3 to 648 cells for N = 1 to 6 |
| the highway | the road's own colouring | the ant, every period | yes, the orbit rewrites what it read | 40 cells per period, unbounded length |

[measured] for the first two, [proven] plus [measured] for the third.

The table is the paper's argument in one place. The register pair is cheap and single-use. The
tree is reusable and costs exponentially in the number of bits. The highway is reusable and costs
nothing beyond its own footprint, and it is the only one of the three that restores itself.

## Why the middle one is a lookup table

The 2^N tree is a real tape in the sense that it can be read many times without change. It is not
a tape in the sense that matters for a machine, because its size is exponential in the number of
bits it holds: 648 cells for six bits, and the floor is 2^N/4 cells by an injection argument
(chapter 4). A tape that costs 2^N to hold N bits is a lookup table, and the paper calls it that.

## Why the third one is the interesting case

The highway is a periodic orbit that reads a fixed set of cells every period and writes the same
set back as it goes. It is the one structure in this work that a reader can return to, and it
returns to itself without any restoring machinery. That is the fact the title names: on this
substrate a visit flips the cell, so the only tape that survives being read is the one whose
trajectory puts the cell back.

## What this chapter does not establish

It does not establish that the highway can carry an arbitrary value. Chapter 20 gives its read set
exactly and chapter 21 gives what a visit to it costs. It also does not claim the three candidates
are exhaustive: they are the three this work built.

## Reproduction

This chapter introduces no new measurement. Its three rows are established in chapters 4, 18 and
20, and each row names the message ids there. The framing is [proven] from the flip theorem of
chapter 14.


# 18 Encoding and reading

<p align="center">
  <img src="assets/chapters/ch18.jpg" alt="Chapter 18: Encoding and reading — Stratum Research Group" width="720" />
</p>

This chapter gives the tape-level accounting behind the proofs of Part I. It adds the two numbers
a machine designer needs and that a proof does not supply: what a read costs in cells when a tape
has to be reusable, and what a reset costs once a tape has been read.

## Encoding

A value lives in a two-cell register pair, and the left cell of the pair holds it. A mixed pair
reads its left cell, which is why the Copy gate's truth table in chapter 8 has 10 giving 11 and 01
giving 00.

Where a cell may write back the colour it read, a non-destructive read exists, and three colours
are the minimum: a wire that goes straight, a cell that turns left for zero, and a cell that turns
right for one. Two colours can fill only two of the three roles. [proven]

## What a read costs when the tape must be reusable

The 2^N tree is the cheapest reusable tape this work found, and its cost is forced. Reading N bits
with write-back cells is an injection from 2^N tapes into (cell, heading) states, four headings per
cell, so the floor is 2^N/4 cells, and a cell can fork a route but never merge one, so routes
cannot be shared. [proven] The build sits close to the floor: 3, 12, 37, 102, 263 and 648 cells for
N = 1 to 6, reading in 2, 6, 14, 30, 62 and 126 steps a pass, with zero cells changed and identical
results on passes 1, 2 and 3. [measured]

## What a merge would have saved, and what it costs

A merged corridor reads one tape at a time from a shared address, and it costs 11, 22, 33, 44, 55
and 66 cells for N = 1 to 6, against the tree's 3, 12, 37, 102, 263 and 648. [measured] The
crossover in cells is N = 3, since 33 cells beat 37, so a merge is cheaper from three bits up. It reads 2 tapes out of 2^N
from N = 2 up, and 3 on the second pass, where the tree reads all of them on every pass.

Reading M tapes costs 11NM against 2^N, so the merge wins only when M is small and N is large, and
never for the case a reusable tape exists for, which is one tape read twice. The destruction also
moves: in the corridor the tape cells consumed per read is zero and the merge cells consumed is one
per bit, so the tape is protected and the machine is spent.

## What a reset costs

One piece of good news, and it is measurable rather than argued. The reset route after a read
depends on how many merge cells are set, not which: 1, 2, 3, 4 and 5 distinct routes for N = 1 to 5
over 2^N tapes. [measured] So a reset can be built as N+1 corridors instead of 2^N. It clears the
machine without knowing what it held, which is enough for rebuilding a decoder between tapes and
not enough for getting the state back.

## The mark tape, and why the restore pass cannot retrace

A cyclic mark tape of eight cells changes 32, 63 and 92 cells after passes 1, 2 and 3. [measured]
The bit is recoverable from the mark in every cyclic rule, and the mark is a uniform colour shift,
so the tape between the read and the restore is self-describing. That suggested the tape could be
restored in place, and it cannot.

On an eight-cell row, pass one marked all eight and touched 33 cells; pass two visited 33 cells and
touched 1 of them, and consumption went from 32 cells to 63. [measured] The restore pass cannot
retrace because the cells it would retrace along have been changed by the pass it is trying to
undo. A two-visit mark and restore pair for both bit values needs four colours, 512 of 65,536
rules, and three colours have none.

## Native addition

A chain of write-back cells does not add, for three structural reasons. [proven] A visit has one
data input, the colour it stands on, so no single visit can express a two-input function such as a
sum. A chain composes rotations, so its data dependence cancels and it routes rather than computes.
And the trajectory length carries no information: the read tree took 6 steps for every one of the
4 two-bit tapes and 62 for every one of the 32 five-bit tapes. With the verified gate figures the
half adder that the gate library cannot build would be about 1,750 to 2,200 steps of ant travel if
it could.

## What this chapter does not establish

It does not establish a reusable tape cheaper than 2^N cells in this geometry, and the injection
floor is the reason to doubt one exists here; what geometry would allow it is open. It does not
close the five-colour space, which was sampled at 20,000 of 3,200,000 rules.

## Reproduction

Message ids: 1a275aa51df3fefb (the cyclic negative, the write-back read, the tree and the mark
tape), 1a275ae59dce5a61 (the merge negative and the reset routes).
Archives: the attachments of both messages, with the shared engine and its validation against
published numbers: 14 of 14 checks, the LLLR trace word of arXiv:2506.10482 symbol for symbol (52
symbols, exact match at offset 105), the period-52 highway, the 105-step onset, and cells-visited
counts at 10^6 steps for RLR (29,524), LLRR (6,654) and LRRRRRLLR (238,136).
Commands: `sh run_all.sh` in each package regenerates the tables. The five-colour census is the
sampled run, seed 12345, 20,000 of the 3,200,000 rules of that space; the mark and restore search
enumerates all 3,200,000. Both are invoked from the package's run_all.sh, which is the record of the
exact flags.
Where the numbers appear: the reports attached to those two messages, sections 1.3 to 1.7.


# 19 The destructive read, in tape terms

<p align="center">
  <img src="assets/chapters/ch19.jpg" alt="Chapter 19: The destructive read, in tape terms — Stratum Research Group" width="720" />
</p>

Chapter 14 proved the ceiling and gave its four closures. This chapter states what the same result
means for a tape, and it is one sentence: a tape read by this machine is a tape written by the
read. Everything else here is the consequence.

## The statement

A value in a register pair is destroyed where it is read, because the ant flips every cell it
visits and reading a pair is visiting it. [proven]

The scope is single-ant lattices. Nothing in this chapter is a claim about multi-ant designs, which
chapter 15 takes separately, or about the 29-state automaton, which is a different substrate and
behaves differently for a reason given below.

## What follows for a tape

A register pair is a one-shot tape. The column tape of chapter 10 shows the price in the only unit
that matters: after one pass, 389 of its 513 cells are flipped, including every corridor cell, and
there is no wire left to walk back on.

Reusability therefore needs one of two things. Either the cells are of a kind that may be left
alone by a visit, which needs write-back rules and three colours (chapter 4), or the trajectory
itself puts back what it took, which is the highway (chapter 20). There is no third route in this
work.

The four closures of chapter 14 are the same statement applied to the machine rather than to a
tape, and each one forbids a way of buying a second read:

- one consumer per register, so a value cannot be read by two gates, and a Copy takes the one slot
  in which the original could have been read;
- no lattice hosts both producers of one gate's two inputs, so a gate's second input is always a
  fresh primary;
- no gate writes two registers from one input, so there is no duplicating head;
- and the collar, which shows that the drawn gates cannot even be given room for a second write
  without being destroyed, with the search for a collared replacement a bound at 9 by 9 cells and
  walk length 18.

The function class follows: at most 2^(n-1) functions of n inputs, 8 of 65,536 at four inputs.

## Why the other automaton in this paper does not have the problem

It is worth stating the contrast inside cellular automata, because it is the reason the two parts
of this paper behave differently. In von Neumann's 29-state automaton a cell that passes a pulse
returns to quiescence behind it: the transmission state is designed to carry without being
consumed, and the excitation count is what makes that possible. The same lattice, with the
transmission states removed and the alphabet cut to two colours, has no such cell, so the only
reader is a walker that writes. The destructive read is a property of the two-state reduction, not
of cellular automata as such.

## What this chapter does not establish

It does not claim that no two-state ant design can read a tape twice. It says that every design
built here cannot, and that the reason is the rule rather than the layout, so any counterexample
would have to change the rule.

## Reproduction

Message ids: the theorem is 1a275ad18fb60546; the four closures are 1a275aac6eda6398,
1a275ab4c929f306 and 1a275bcd237a5135; the consumption counts are 1a2757b1675bf6b3; the write-back
read is 1a275aa51df3fefb; the transmission-state contrast is 1a275789f2fc752d.
Archives, scripts and commands: see the reproduction blocks of chapters 4, 10, 14 and 20, which
this chapter summarises. No new run is reported here.


# 20 The highway as the one self-restoring tape

<p align="center">
  <img src="assets/chapters/ch20.jpg" alt="Chapter 20: The highway as the one self-restoring tape — Stratum Research Group" width="720" />
</p>

This chapter establishes the result the title turns on. The highway reads a fixed set of cells
every period, every one of those cells is load-bearing, and the orbit puts back what it reads. It
is the only structure in this work that a reader can return to, and it restores itself without any
machinery.

## The orbit

The highway is a periodic orbit of 104 steps with drift (-2,-2) per period, that is two cells along
each axis, laying 12 new black cells per period and restoring the heading. [measured] Chapter 7
gave the turn arithmetic: 58 right turns and 46 left turns per period.

## The read set

Taken relative to the ant's position at the start of a period, the ant reads a fixed set of cells,
the same set in every period. At the phase used for the dependency test it reads exactly 40
distinct cells, in a 6 by 9 box, x in [-4, 1] and y in [-8, 0]. [measured]

The count depends on the phase and the width does not. Recomputed at all 104 phases, the number of
distinct cells read in one period runs from 38 to 53 with a median of 44, and 23 of the 104 phases
give exactly 40, because the ant revisits cells inside a period and which revisits fall inside the
window depends on where the window starts. What is invariant is the extent of the swept set in the
direction normal to the drift: 10.000000 cells at every one of the 104 phases. [measured]

So the 40 belongs to the reference phase and the 10.000000 belongs to the road.

## Every cell in the read set is load-bearing

Flipping any single one of the 40 at the start of a period changes the trajectory within 60
periods: 40 of 40 at the reference phase, and 41 of 41 and 38 of 38 at two other phases on an
independent reimplementation, comparing the whole trajectory rather than its endpoint. The control
is 60 cells with |dx-dy| greater than 16, that is outside the swept band, flipped one at a time:
they leave the trajectory identical, 60 of 60 at each phase tested. [measured]

So the read set is the dependency set for the period it is taken in, not a superset of it.

## Why it restores

The orbit writes as it reads. Each period lays 12 new black cells, and the cells it reads are the
ones its own colouring requires, so the trajectory re-establishes the read set for the next period
by running. The dependency statement is finite: a 104-step table plus induction over periods, which
is 20 lines of code that rerun in 0.2 seconds. [proven]

That is not a proof of permanence from an arbitrary start; it is a proof that a configuration
already holding the highway's colouring on the swept set stays a highway for ever. Chapter 21 keeps
the distinction, and the general conjecture is untouched.

## What a drawn gate does instead

A gate does not restore its body. One traversal of the real gate leaves 50 of 123 AND body cells
changed, 30 of 38 for NOT and 46 of 76 for Copy, on every row of the truth table. [measured] A
search of 227,898 legal walks per case over 28 register-and-heading cases found no small restoring
body, and the library has no restoring structure at all.

So the comparison is exact and it is the paper's central one. The road is a trajectory that
restores its own read set. A gate is a body that does not. That is why the road can be read again
and the machine cannot, and it is why the ceiling of chapter 14 is a statement about gates rather
than about the substrate.

## What the highway tape can and cannot hold

It can be read repeatedly, which no other tape here can. It cannot hold an arbitrary value: its
content is the road's own colouring, so it is a tape whose message is itself. The next chapter
measures what a visit costs it, and the answer is why it cannot be used as a channel.

## Reproduction

Message ids: 1a2703e70717b44e (the clearance measurement, which contains the read set and the flip
test), 1a2709c35cccc1f5 (the proof ledger, which states the 38 to 53 across phases and the
10.000000 invariance), 1a2707b2c330eacc (paper version 3 section 6.1, where the read set is derived
and re-derived on a second implementation), 1a275d3afaf5a8d2 (the gate bodies that do not restore).
Archives: the clearance package attached to 1a2703e70717b44e, with the simulator, the scripts and
every run; the version 3 zip; the proof ledger txt and pdf.
Commands: the read set and the flip test are regenerated by the clearance package's run_all.sh; the
ledger's own numbers are the same computation at all 104 phases, which the version 3 zip repeats.
Where the numbers appear: clearance report sections 1 and 2 (40 cells, 40 of 40, 60 of 60); the
ledger (38 to 53, median 44, 10.000000 at every phase); version 3 section 6.1 and its table.


# 21 What the road needs, and what a visit costs it

<p align="center">
  <img src="assets/chapters/ch21.jpg" alt="Chapter 21: What the road needs, and what a visit costs it — Stratum Research Group" width="720" />
</p>

This chapter establishes what a highway requires of the plane it runs in, and what happens when
something disturbs it. The first is a proof and it moves a published number. The second is a
measurement, and it is the reason the road is a tape that can be read but not written.

## The question

The road forms about 24 cells outside the material, on the maximum-radius measure of chapter 7. Is
that a description of where it happens to end up, or a requirement?

Version 2 of the highway work answered by putting the material in a corridor and narrowing the
corridor, and found a width below which no highway forms. That measurement is in chapter 32. This
chapter asks the same question of the road's own structure, exactly.

## The theorem

A highway cannot run in a corridor narrower than 10.0 cells of clear plane.

The proof has two steps. The road's future depends on the swept set S, the union over periods of
p + k(-2,-2) + R where R is the read set, and the road requires on S exactly the highway's
colouring, by the flip test of chapter 20. For the 50 per cent random material used in the
experiments, any nonempty intersection of S with material contradicts that colouring with
probability 1, so S must lie in the clear part of the strip. S is a band 7.071068 cells wide
measured perpendicular to the drift, which is 45 degrees to the walls, so its extent in the
wall-normal direction is 7.071068 times root 2, which is 10.000000 cells. A strip narrower than 10
cannot contain it. [proven]

What the theorem assumes, stated with it: it is about the standard highway orbit, so a different
periodic orbit with a narrower footprint would not be excluded, and no such orbit is known for this
rule; it is a necessity bound on the road running, not on the road forming, so it says nothing
about whether the ant can reach the orbit from an arbitrary start; and it uses the material's
randomness only to turn contradicts the colouring into contradicts it with probability 1, so with
adversarial material the statement would need the material excluded from S outright.

What is not proved: why the ant needs about 10.5 rather than 10.0 cells, which is the boarding
residual, of order half a cell at k = 512 and 2.8 cells at k = 8; the exact threshold for a given
detection rule; the k-dependence of that residual; and permanence itself. [open]

## The 19 cells, attributed

Version 2 of the highway work reported 19 cells of clear plane as a property of the road. The
attribution was wrong in a way that flattered the road.

The 19 is about 10.5 cells of road plus about 9 cells of room the detector's own requirement needs.
Every extra period of consistency a detector demands costs 1.88 cells of clearance, mean over seven
sizes with a standard deviation of 0.07 across those seven sizes; the k = 512 fit on its own gives
1.879 with a standard deviation of 0.065. The slope is the highway's own drift of 2 cells per axis
per period less the small chance of a lucky coincidence carrying a pair. [measured] So the sentence becomes: a road cannot run with less than 10 cells of clear
plane, and a road that satisfies a six-pair detector needs about 19.

The one place the fit and the theorem can be checked against each other is the weakest detection,
two consecutive period pairs. Extrapolated to infinite material it comes out at 9.61 cells, interval 8.00 to 10.30,
against a proved bound of 10.0. The agreement is within about half a cell, and it lands marginally
below rather than above, which is the right direction for a fit to fail. Where the two disagree the
theorem stands, because it is exact and the fit is not.

## What a visit costs the road

Establish the 104-step highway, then flip one cell that the ant is about to visit. The cost of
getting a highway back is between 415 steps and more than 8,000, and in one case it never returned
inside the budget. [measured]

A highway does come back, but not the same one: the phase is destroyed, so whatever the trail
encoded is gone. That is the measurement behind the paper's reading of the road as an attractor
rather than a channel. An attractor returns to its set; a channel would return the value it
carried. The road does the first and not the second, and a computer built on it would lose its
state to a single defect.

## What the certificate does and does not certify

The certificate of chapter 7 checks the read pattern and the drift over 21 periods after the
detector fires. It has never passed on a configuration with no road, and it has never withdrawn a
pass it gave. Chapter 32 gives those rates. What belongs here is what the test is.

It certifies periodic translation, not Langton's highway. Two rule strings, RRLL and RLLR, fire the
detector and pass the certificate 10 of 10, with onset exactly 104, the earliest the detector can
report. They are not highways: with a fixed turn sequence the ant never reads a cell, so its path
is a closed turning cycle and a straight diagonal drift of two cells every four steps, whose read
pattern repeats with period 4 and hence with period 104. [measured]

For rule RL, which is the subject of this paper, the two coincide in every run measured, so no
number here moves. But the sentence "the certificate passes" should be read as "the ant is in a
periodic translating orbit", and anyone pointing this detector at another rule will get straight
lines certified as roads.

## What this chapter does not establish

It does not establish that the road cannot carry a value under some other encoding. It says that a
single-cell defect destroys the phase, that the read set is the road's own colouring, and that
together those make the road a tape with one message.

## Reproduction

Message ids: 1a2703e70717b44e (the read set, the flip test and the clearance proof),
1a2703f69cabdd56 (the certificate's false positives and the RRLL/RLLR cases),
1a274c58e7a76e8e (the damage test), 1a2707b2c330eacc (version 3 sections 6.2 to 6.4).
Archives: the clearance package with the simulator, scripts and every run; the lag and certificate
package langton-lag-cert-2026-12-13.zip; the census package attached to 1a274c58e7a76e8e, which
contains langton.py and the damage test.
Commands: `sh run_all.sh` in each package; the damage test is the flip-one-cell loop in
langton.py, run from the census package's own script.
Where the numbers appear: clearance report sections 1 and 2 (the theorem, the 40 of 40, the 1.88
slope); the certificate email for 0 of 500 and the RRLL/RLLR result; the census report for the 415
to more than 8,000 step recovery.


# 22 The 29-state machine

<p align="center">
  <img src="assets/chapters/ch22.jpg" alt="Chapter 22: The 29-state machine — Stratum Research Group" width="720" />
</p>

This chapter establishes that the 29-state automaton is implemented correctly, and that the claim
is tested rather than asserted. The rule is short enough to state and subtle enough that eight
different wrong readings of it all produce plausible behaviour, so the chapter is mostly about what
catches them.

## The three subtleties

One-way transmission. A transmission state passes an excitation in one direction only, and the
direction is part of the cell's state. A cell cannot be excited from behind.

Kill dominance. The reverse process kills a cell, and killing dominates reception: if a cell is
killed and receives in the same step, it is dead. This is what makes an unexcitable region a
barrier.

Growth. A cell that receives a growth sequence goes through sensitized states to a transmission
state, in the order chapter 3 tabulates. Growth is a sequence of states, not a jump.

Each of the three can be got wrong in a way that still produces growth, still passes pulses and
still kills sometimes. That is why the batteries exist.

## The simulator

The engine is a memoising block stepper. It interns a block's content to an integer id and memoises
on the canonical ids of its nine-block neighbourhood, so identical neighbourhoods cost one
computation however far apart they sit, and the memo survives across steps. It is not full
hashlife: block interning only, so cost still grows with live area, and time doubling is still
needed for a very long run (chapter 26).

The memoisation is exact, which is checked against the dense stepper rather than assumed: identical
results on 12 random configurations over all 29 states for 30 steps, and on a growing construction
tracked across many blocks for 60 steps. [measured] The speed-up on a uniform 400-cell wire over 400
steps is 0.65 seconds dense against 0.09 seconds memoised, 7.4 times, with an identical result.
[measured]

## The thirteen validations

Thirteen runs, all passing, each aimed at one part of the rule. [measured] The one that matters is
the pulse sequence: a cell receiving 10000 goes U, U, S-eps, S-0, S-00, S-000, T000, T001, which is
Burks' own table on p.154, in order, from a live wire. That single run exercises the direct process,
the growth tree, the propagation delay and the decay of an excited state.

The others cover the unexcitable state (stable, and a lone pulse cannot excite it), wire cells
returning to quiescent behind the pulse, the confluent as a conjunction with two units of delay and
one input producing nothing, the reverse process killing and killing dominating reception, a
four-cell loop circulating a pulse with measured period 4, growth sequences 1011 and 1111 producing
T100 and C00, ordinary stimuli not exciting special states, the confluent converting an ordinary
stimulus into a special one, and a four-cell ring feeding a confluent that keeps constructing, 6
live cells at t=0 to 12 at t=40.

## The batteries

Three batteries, one per subtlety, 877 cases in total, 877 pass and 0 fail. [measured] Growth code
38 of 38, one-way transmission 251 of 251, kill dominance 588 of 588. Of the 877, 188 are cases
where a wrong reading gives a different answer, so those are the cases doing the work.

Eight deliberately wrong implementations were written and all eight were caught, and the batteries
are not redundant: the growth battery alone catches the fixed-width decode in 29 cases; the kill
battery alone catches reception-wins-a-tie in 28, a killed cell dropping its pulse in 34, one unit
of confluent delay in 49, a confluent conjoining any class in 30, and a confluent immune to the
reverse process in 147; the one-way battery catches mutual pointing in 44 and confluent-emits-back
in 35. [measured]

The batteries also caught two bugs in our own reference model while they were being built. A
confluent conjoins over every ordinary neighbour pointing at it, not over the inputs that happen to
be arriving, so two permanent inputs mean one pulse never fires it. And a cell that dies and is then
stimulated starts a growth sequence, so a comparison has to stop at the death step or it measures
the growth battery instead.

## What the sensitivity analysis adds

The analysis is not decoration: it finds cases nobody thought to write. [measured]

For the one-way battery there is one direction that predicts the subtlety almost completely. PC1 is
mutual pointing, loading -0.705 on mutual and -0.609 on recv_points_back, correlated with the outcome
at -0.624, and the bite rate is 0.492 in the bottom quartile against 0.000 in the top. Sobol agrees:
recv_points_back is 0.413 first order and 0.837 total.

For the kill battery there is no such direction, and that is the finding. Every first-order index is
at or below 0.058 while total order runs 0.537 to 0.651, and Morris has a mean absolute effect of
1.219 with a standard deviation of 2.66 on both arrival steps. The rule only bites when two arrivals
coincide, so it lives in interaction and not in any one factor. k-means picks out the same-step
clusters at a 0.500 bite rate against 0.000 to 0.095 everywhere else.

For the growth battery no single bit matters, with first order 0.026 to 0.045, but the word does,
with totals 0.754 to 0.821. That is the argument for enumerating all sixteen words rather than
sampling them.

The shape across all three: the deciding feature is a relation between cells, never a property of
one cell. Seed 20261214 throughout, and no random configuration generation anywhere.

## What this chapter does not establish

It does not establish that the transcription is complete, which is chapter 23's count, and it does
not establish that the engine is fast enough for a large run, which is chapter 26's measurement.

## Reproduction

Message ids: 1a275789f2fc752d (the simulator and the thirteen validations), 1a2757e6d36f0077 (the
877-case battery, the mutation matrix and the sensitivity analysis).
Archives: vn29.py, validate.py, validate2.py and validation-output.txt from the first;
vn29_subtlety_batteries.zip from the second, with every .py, every log, the three case files,
report.txt, pca_output.txt, tables_mi_kmeans.txt, tables_sobol_morris.txt and mutation_table.txt.
Commands: `python3 validate.py` and `python3 validate2.py` for the thirteen validations;
`sh run_all.sh` in the battery package regenerates the 877 cases, the mutation matrix and the
tables. Seed 20261214, and the exact command for every run is at the end of the battery report.
Where the numbers appear: stage-one report section 2 (V1 to V13 and the 7.4 times memoisation);
battery report sections 1 to 3 (counts, mutations, sensitivity).


# 23 The organ inventory, and the layer table

<p align="center">
  <img src="assets/chapters/ch23.jpg" alt="Chapter 23: The organ inventory, and the layer table — Stratum Research Group" width="720" />
</p>

This chapter establishes how much of von Neumann's machine is on paper at cell level. The answer
is the count, and the count is the result: three organs transcribe as printed, one is transcribed and
driven without reproducing, three are not yet transcribed, two are hybrids whose periphery is cells
and whose interior is sub-blocks, seven are cell-level schemas over parameters, four are organ-level
schematics with no cells at all, and the constructor itself is a block diagram.

The ledger's summary line still reads "of eighteen organs, three transcribe as printed", and its rows
now number twenty-one organs, because the constructing arm was split into six rows as its operations
were worked through. This chapter follows the rows, and it quotes the eighteen only where it quotes
the ledger's own sentence.

## The count

One row per organ, split by what transcribing it actually requires. [measured]

| class | organs | what transcription means |
|---|---|---|
| cell-level fixed, transcribed | constructing arm head (44b, 44c), constructing arm horizontal advance (45a, 45b with the printed p.274 sequence), crossing organ (42) | type it in and compare against the printed frames |
| cell-level fixed, transcribed and driven but not reproduced | constructing arm vertical advance (46a to 46c) | three frames typed in and driven; the symbol string and the drawing disagree on which cell takes which state |
| cell-level fixed, not yet transcribed | constructing arm head (44a), the retreat with gamma-delta (47, 48), the starting stimulus (49, 50) | 44(a)'s label overlaps the cell, so it is recorded unread rather than guessed; the other two are pending |
| cell-level fixed configuration, counted separately | direct-process configuration (12) | type in the eight frames and run |
| hybrid: cell periphery with sub-blocks inside | state organ (43), static-dynamic converter (53) | draw the periphery at cell level, then instantiate the blocks inside |
| cell-level parametric | pulser (15-16), periodic pulsers (17-20), decoder (21-22), counter (23-24), discriminator (25), recognizer (26), coded channel (27-30) | instantiate at stated k and u, and record the choice |
| organ-level schematic | tape unit (31-37), RWE (39), control organ CO (40), RWEC (41) | design it |
| block diagram | the constructor (50, 54, 55, 56) | design it |

The three that transcribe as printed are the arm head from 44(b) and 44(c), the arm's horizontal
advance from 45(a), 45(b) and the sequence printed on p.274, and the crossing organ of Figure 42. The
arm's vertical advance is a fourth fixed row and it is not one of the three: the ledger records it as
three frames transcribed and driven and not reproduced, because the symbol string and the drawing
disagree on which cell takes which state, and chapter 24 says the same. The retreats and the
starting stimulus are pending. The Figure 12 configuration is a fourth
cell-level object and it is counted separately because it is a configuration rather than an organ,
so three organs and one configuration make four objects and the two counts are not the same count.
The state organ of Figure 43 is not among the three: its class was corrected to hybrid when the page
was opened, because its periphery is cells and its interior is two Alternate PP(1) blocks, and the
same reading moved the static-dynamic converter of Figure 53 into the hybrid row. That is the
ledger's count and this table follows the ledger's rows, read from the current copy of `ledger.md`,
the one attached to 1a27629a7f148dfb. An earlier copy of the same file still carried the arm as a
single row marked pending, and a checker reading that copy counts the arm advance twice over: once as
transcribed when the ledger had not yet recorded it and once as pending after it had.

The Figure 12 configuration prints a 2 by 4 block of cells at eight consecutive time steps with
every cell labelled, and all eight frames match cell for cell when typed in and run. [measured] Run on past the figure, the configuration grows a channel to
the right at one new cell every five steps, 5 live cells at t=0 and 12 at t=40.

Two of the four schematic rows were checked rather than assumed, and both changed the plan. Figure
39(a) is sub-blocks labelled PP(110110), Phi-1 and Psi, with hatched unexcitable regions and
decimal delay numbers along the paths, 0.6, 0.10, 0.14, 0.24, 0.0, 0.8, 0.12, 0.26, 0.27 and
0.31. Figure 41(a) is boxes labelled CO-1 to CO-4 with port labels and a dashed boundary captioned
as the inputs to and outputs from CU. Neither contains a single cell, so there is nothing to stitch
and the two largest organs are design, not transcription. [measured]

The count moved when the caption-only rows were opened: three were opened and two changed class,
both downwards, which is why the state organ and the static-dynamic converter sit in the hybrid row
and not with the fixed ones. [measured] So the number in this chapter is the settled one, and it is
the ledger's own count rather than a recount of it.

## The layer table

The inventory gives the count; the layer table gives the boundary, one row per level of the design.
[measured]

| level | status |
|---|---|
| the rule | printed, and reproduced twice (chapter 3) |
| small organs | printed at cell level |
| large organs | printed as schematics |
| the five arm operations | printed, and now reproduced (chapter 24) |
| the construction algorithm | printed in full (chapter 25) |
| the machine that runs the algorithm | not printed |
| the whole constructor | not printed |

The last two rows are the paper's, and the credit above them is the book's. That is a different
claim from the one this programme started with, and the corrections part records the change.

## What Burks says, in his own terms

Burks, on Figure 50, says the figure is not drawn to scale because the universal constructor is very
much larger than shown, that the loop for reading L is not shown, and that neither is the
arrangement for lengthening and shortening the loop. On the same page he says the essential step
remaining in von Neumann's programme is to design the construction unit CU.

So the book states the gap itself. The contribution here is not discovering it but counting it,
which is what makes it usable: three organs can be typed in, seven need a parameter choice
recorded, four and the constructor are design.

## The provenance ledger

Every organ carries a row: its figure, its class, whether the page was seen and at what resolution,
the parameter choice where there is one, its status, and whether the part is HIS, transcribed from
a drawing, or OURS, designed from prose. [measured]

The four schematic organs and CU are marked OURS. That is the consequence of the inventory rather
than a claim of originality: those figures give sub-blocks and delays, not cells, so any cell-level
version is a design decision that has to be recorded and defended.

## What this chapter does not establish

It does not claim the book's design is incomplete in a way that matters to von Neumann's argument.
His argument is about existence, and it does not need a cell-level CU. What the count establishes
is that a reader who wants to run the printed design cannot, because the printed design is not
printed at that level.

## Reproduction

Message ids: 1a27627f8e5a9c63 (the count settled, and it went down to three), 1a275d9f08cbe394
(the counted inventory and the honesty note on caption-only rows), 1a275d9471f7e0a1 (the three-class
division, and Figures 39 and 41 opened), 1a27629a7f148dfb (the current `ledger.md`, 6,244 bytes,
which records the arm's horizontal advance as VALIDATED and its vertical advance as not reproduced),
1a275da7e9c9d2bb (the earlier ledger, superseded on the arm rows).
Archives: vn29_stage2_figure_fidelity.zip, updated in place at each run, with ledger.md and the
stage-two report; the inventory and addendum packages attached to the two inventory messages.
Commands: `sh run_all.sh` in the stage-two package; the page images are read at 600 dpi and the
figure work is `python3 fig12.py`, `python3 measure.py`, `python3 toolkit.py`.
Where the numbers appear: the stage-two report section 1.6 and the line "Of eighteen organs, three
transcribe as printed"; the addendum for the three-class division and the Figure 39 and 41 delays;
ledger.md for the HIS and OURS column.


# 24 The arm, as printed and as reproduced

<p align="center">
  <img src="assets/chapters/ch24.jpg" alt="Chapter 24: The arm, as printed and as reproduced — Stratum Research Group" width="720" />
</p>

This chapter establishes the first organ operation reproduced from the book, and states the one
that is driven but not yet reproduced. The horizontal advance of the constructing arm was recovered
from von Neumann's own printed stimulus sequence and runs on the simulator. The vertical advance
runs but does not reach the printed frames, and it is recorded as neither an organ failure nor a
validation.

## The head, typed in

Two of the three forms of Figure 44 were transcribed cell for cell at 600 dpi. [measured]

44(b), head fed from the left, ten cells: row 1 all special-right, row 2 four ordinary-right with
E2 turning ordinary-up, and the ports s and o on the left edge.

44(c), head fed from below, ten cells: row 1 both special-right, rows 2 to 5 special-up in column D
and ordinary-up in column E, with ports s' and o' on the bottom edge.

Both are stable: every cell in one of the ten quiescent states, forty steps, no drift. [measured]
That is the check Burks' definition of an initially quiescent automaton demands, and the first thing
a wrong transcription breaks.

44(a) is recorded as unread, not transcribed. The s' over o label and the stroke marking the special
element overlap the cell in the scan, so it cannot be read with confidence. It is the same head as
44(c) cut short and it would be easy to fill in from 44(c). It was not filled in, because a guessed
cell in the parts bin is worse than a visible gap.

## The horizontal advance, reproduced

The stimulus sequence was in the book, in the paragraph on p.274 that explains the notation of
Figures 44 to 50: 11101101110000 into s or s', with the four sub-sequences and what each does.

Driven into the s port, the simulator reproduces all four effects in order on the named cells.
[measured]

| sub-sequence | effect | steps |
|---|---|---|
| 1110 | C1 goes U, S-eps, S-1, S-11, T130, which is special-down | 3 to 6 |
| 1101 | C2 goes U, S-eps, S-1, S-10, T120, which is special-left | 8 to 11 |
| 1 | B2 goes from special-up to U | 13 |
| 10000 | B2 goes U, S-eps, S-0, S-00, S-000, T000, which is ordinary-right | 14 to 18 |

The final block is A1 T100, B1 T100, C1 T130, A2 T000, B2 T000, C2 T120, which is exactly the
prose's symbol string.

That is the first organ operation reproduced from the book, and it corrected a reading of ours. We
had transcribed Figure 45(b) as C2 unexcitable and B2 ordinary-left. The prose says C2 becomes
special-left and B2 ordinary-right, and the simulator agrees with the prose. So at 600 dpi the
drawing is the weaker source: a double arrow and a single arrow are easy to confuse at that size,
and a direction is easy to misread where a cell boundary cuts the arrow.

The method note follows from that and it is used throughout Part IV: where a figure and the prose
disagree, the prose has been right every time so far, and the simulator adjudicates. [measured]

## The vertical advance, driven but not reproduced

Figure 46 was driven with the same notation. The result is a negative and it is recorded with its
own terms. [measured]

Against the printed frames, (b) matches 2 of 5 cells and (c) matches 2 of 5, with a clean control.
So the mechanism is demonstrated, the schedule is not right, and the frames are not reached. It is
not recorded as an organ failure, because the mechanism runs, and not as a validation, because the
frames do not match.

The suspect is named and it is a reading of the notation rather than a fault in the book. Figure
46(b) has five symbols and the drawing shows three ordinary-up arrows where the string has two,
which is the same kind of discrepancy that was our misreading in 45. The test is cheap: drive the
sub-sequences one at a time and record which cell changes at each stage. It was run, and it is
chapter 3's schedule result. The schedule reading is confirmed, since each sub-sequence changes
exactly one cell in the order the string lists, and the states produced are not the ones the symbols
name. So the drive is wrong, not the notation, and two candidate causes are open: the sub-sequences
may need gaps between them, or a cell still in a transmission state may refuse a growth sequence, in
which case the kill must complete before construction starts. [open]

## What is not started

The retreats of Figures 47 and 48, the construction of 7 and 8, the crossing organ run, time
doubling and CU. None of them is half-written; the run stopped clean at its limit.

## Reproduction

Message ids: 1a276288e103440f (the horizontal advance reproduced, and the figure misreading
corrected), 1a27628e9d8ee0b6 (the rule confirmed twice and the algorithm located),
1a2762954e4080fc (the vertical advance negative, with the suspect named),
1a27629a7f148dfb (the schedule test), 1a275da7e9c9d2bb (the head transcribed and checked
quiescent).
Archive: vn29_stage2_figure_fidelity.zip, updated in place at each run, with the stage-two report
and ledger.md.
Commands: `python3 vn29.py` drives a sequence into a port; `python3 fig12.py`, `python3 measure.py`
and `python3 toolkit.py` are the figure and measurement runs; `sh run_all.sh` regenerates the
package.
Where the numbers appear: the stage-two report's arm sections, rewritten in place at each run, and
the message that carried the run: the four sub-sequences and the final block in 1a276288e103440f,
the 2 of 5 matches in 1a2762954e4080fc, the schedule test in 1a27629a7f148dfb.


# 25 The construction algorithm, printed in full

<p align="center">
  <img src="assets/chapters/ch25.jpg" alt="Chapter 25: The construction algorithm, printed in full — Stratum Research Group" width="720" />
</p>

This chapter establishes what the book does specify about construction, and it corrects the
framing this programme started with. The algorithm the construction unit must execute is printed in
full on pp.275-276, in terms of the five arm operations, with the parameters coming off the tape.
What is missing is the machine that reads the tape and emits the pulse sequences, which is a smaller
and much more precise gap.

## The algorithm

Four steps, as printed. [measured] transcription.

1. Extend the arm to the upper left corner of the secondary area: x1 + 2 horizontal advances, then
   y1 + beta vertical advances.
2. Repeat alpha times: alpha - 2 horizontal advances, then alpha - 2 horizontal retreats with gamma
   and delta, then two vertical retreats.
3. Inject the starting stimulus from below into the cell at (x1 + 1/2, y1 + 1/2).
4. Withdraw: y1 vertical retreats, then x1 + 2 horizontal retreats, with gamma and delta always U.

The parameters x1, y1, alpha and beta come off the tape. The algorithm is therefore a description of
what the machine does with a description tape, which is the whole point of the design: the same
machine constructs any initially quiescent automaton in the first quadrant.

## The retreat sequences

Retreats are given the same way as advances: to leave a cell holding C, the sequence into s or s' is
1101111111. [measured]

The strings are in the book's compressed notation and the compression is additive. The retreat
example on p.275 decodes as 1 + 1011 + 1 + 1111 = 1101111111. [proven] from the notation, and
[measured] as a run.

## What this changes

The programme began with the claim that the construction unit was never designed. That is wrong in
the book's favour and the correction is recorded rather than quietly dropped.

What the book gives: the rule, the small organs at cell level, the large organs as schematics, the
five arm operations, and the construction algorithm in full. What the book does not give: the
cell-level machine that reads the tape and emits those pulse sequences, and the assembled
constructor. The layer table in chapter 23 is that boundary written out row by row.

So the stopping point is not "CU is unspecified". It is: the specification exists at the level of
operations and algorithm, and the cell-level controller that would run it does not.

## What this chapter does not establish

It does not establish that the algorithm is correct, and it does not run it. Two of the operations
it is composed from are in the state chapter 24 describes: one reproduced, one driven but not
reproduced. The algorithm can only be run once its operations are.

## Reproduction

Message ids: 1a27628e9d8ee0b6 (the algorithm, the five operations and the retreat sequence),
1a276288e103440f (the notation as a schedule, and the decode used for the retreat example).
Archive: vn29_stage2_figure_fidelity.zip; the pages are pp.275-276 of Burks (1966), read as page
images.
Commands: none beyond the transcription itself; the decode is arithmetic on the printed strings and
is checked by driving 1101111111 into a cell and reading the state it leaves, with `python3 vn29.py`.
Where the numbers appear: the stage-two report's algorithm section, and the message that carried it.


# 26 What the construction unit must do, and what is missing

<p align="center">
  <img src="assets/chapters/ch26.jpg" alt="Chapter 26: What the construction unit must do, and what is missing — Stratum Research Group" width="720" />
</p>

This chapter names the gap precisely, gives the pass condition that would close it, and measures
the compute that a large run would need. The measurement matters because the obvious objection to
this whole part is that it is a compute problem, and it is not.

## The gap

CU is design, not transcription. Section 5.2 of the book specifies behaviour: a coordinate system
with an origin, a secondary automaton occupying a rectangle of width a and height b at (x1, y1), and
the arm's operations described as sequences of stimuli. The algorithm of chapter 25 says what those
sequences must be and when. What is not printed is the cell-level machine that reads the description
tape, computes x1, y1, alpha and beta, and emits the sequences.

So the missing organ is a controller, and its specification is unusually good for a design job: it
has an input format, an output format, an algorithm in four steps, and two of its operations
already running. [open]

## The pass condition

Fixed in stage one and unchanged: offspring tape cell-for-cell equal to the parent description
tape, no tolerance, the step recorded, reproduction by one command. [measured] as a specification,
not yet as a result.

The alternative valid outcome is a named step and a named missing organ, which is what chapter 23
supplies if the assembly is not attempted. Either outcome is a result; neither is a half-finished
run.

## The compute, measured

Both engines were benchmarked on the Figure 12 channel. [measured]

| engine | cell-steps per second |
|---|---|
| dense stepper | 1.0e5 to 3.9e5 |
| memoising block stepper | 5.7e5 to 3.1e6, best case 3.13e6 |

At the best measured rate, a machine the size of the nearest working constructor, Nobili and
Pesavento's 6,329 cells at period 6.34e10, is 4.0e14 cell-steps, which is 4.1 years of wall clock.
That is an upper bound on what this implementation needs and not a verdict: time doubling collapses
exactly the empty space the offspring grows into, and that is where most of the work goes.

The implementation benchmark is 18 runs, channels replicated by steps by block size, with the
outcome as log10 cell-steps per second. It is a small descriptive set and the report says so; the
scree is 0.333, 0.333, 0.333 because the factors are orthogonal by design. What it shows: steps
carries most of the throughput variance, Sobol 0.523 first order and 0.554 total; copies second,
0.195 and 0.435; block size last with a real interaction, 0.038 and 0.256. And block size 16 beats
8 on the larger structures, 1.82e6 against 1.02e6 cell-steps per second at fifty channels and a
thousand steps, losing only on the smallest. [measured]

## Time doubling

Attempted, not finished, and the reason is worth recording because it is a design obstruction rather
than a missing afternoon. Two formulations were worked through and both blow up. [measured]

A sliding-window recursion needs a window that grows with the number of doublings, so the
sub-problem count is exponential. An aligned-tree recursion needs the node's parent for context,
which means restructuring the engine around a tree with parents, and a half-finished version would
be a fast simulator whose results could not be trusted.

So the position is: time doubling is bounded engineering with the dense stepper as an oracle, and it
should be finished before any large run. It gates the 4.1-year figure, not the design.

## Order of work

Revised after the drawing check, and it is the order the paper would follow: finish the cell-level
fixed set, the constructing arm first and then the crossing and state organs, each checkable against
printed frames; instantiate the parametric organs at recorded parameters, starting with the pulser
because every other organ uses one; treat the schematic organs as design and say so; and finish time
doubling before anything assembled is run.

## Reproduction

Message ids: 1a275789f2fc752d (stage one: the pass condition and the stopping point),
1a27627f8e5a9c63 (the compute measured, the capped run and the named stopping point),
1a27628e9d8ee0b6 (the algorithm, which is what makes CU a controller rather than an unknown).
Archive: vn29_stage2_figure_fidelity.zip and the stage-one attachments; the compute benchmark is in
the stage-two report with its 18 runs.
Commands: `sh run_all.sh` in the stage-two package; the benchmark is the run recorded in the report's
compute section, with block sizes 8 and 16 and the channel counts as listed.
Where the numbers appear: stage-one report sections 1 and 4 (the pass condition, the engines);
stage-two report's compute section (the rates, the 4.0e14 cell-steps and the 4.1 years, the
benchmark's Sobol indices).


# 27 The dataset and its family

<p align="center">
  <img src="assets/chapters/ch27.jpg" alt="Chapter 27: The dataset and its family — Stratum Research Group" width="720" />
</p>

This chapter states what the onset programme measured, on what configurations, and at what sample
sizes. It is placed first in Part V because every number in the following five chapters is a
number about a family, and a family stated late reads as a caveat rather than as part of the claim.

## What the paper's own runs cover

| dataset | configurations | runs |
|---|---|---|
| baseline onset distribution | 50 per cent clouds, half-width k drawn uniformly from 8 to 32, ant at the centre | 10,000 |
| size study | 50 per cent clouds at seven half-widths, k = 128 to 4096 | 820, of which 120 at k = 4096 |
| corridor sweep | 50 per cent cloud in a corridor of m clear cells each side, on a torus | 5,340, plus 1,260 open-plane controls |
| shape families | disc, annulus, triangle, two discs, graded cloud, square cloud | 180, 30 each |
| unbounded wall | stripes of half-width 10, 50 and 200, and a half-plane | 80, 20 each |
| infinite cloud | hashed coordinates, densities 0.5, 0.25, 0.75 | 5 runs, 8 billion ant steps |
| lag campaign | k = 4096, 8192, 16384 | 1,278, of which 973 added in the last campaign |
| certificates | cloud runs, rule strings, sub-threshold corridors, solid blocks, small clouds | 1,581 |

[measured] Every entry is a count of runs, not an estimate.

The sizes span 144 black cells to 8.4 million in the size study, 33,024 to 33,562,624 black cells
across the 820 runs, and 134 million and 537 million at the two largest sizes of the lag campaign.
The step caps are 20,000,000 for the distribution and the size study, and 1,500,000,000 for the lag
campaign, where the largest single run is 890,657,560 steps and every run reached the highway well
inside its cap. Nothing in any of these datasets was censored. [measured]

## The one external dataset, and its family

One dataset is not ours. A repository created in September 2026, described as made by an AI in one
session, reports 41,835,387 simulated configurations, every one of which built the highway: a full
enumeration of every configuration in boxes up to 5 by 5, which is 33,620,498 runs with a longest
delay of 233,232 steps; random boxes from 5 by 5 to 512 by 512 at densities 0.05 to 0.95, 4,730,000
draws with a longest delay of 1,323,594 steps; and adversarial searches. [measured] by that
repository, unreviewed, and not reproduced here.

It is used once, in chapter 31, as the check on a tail extrapolation. No chapter rests on it alone,
and its family is stated with it: boxes up to 512 on a side at densities from 0.05 to 0.95.

Our own enumeration of the two-colour k = 5 box is finished, and the maximum is now this work's own
number. It ran all 33,554,432 configurations of the box, every one certified, with no step cap and no
grid boundary reached. The maximum is 233,232 steps at configuration 31,064,692, which certifies at
step 235,418, and it occurs once. The full onset histogram has 75,898 distinct onset steps, from a
minimum of 32 to that maximum, and it is byte-identical to the external repository's committed file,
SHA-256 de91bd78e40d7f4985725c74966d4d11a4ed4ee221352a0ce4bf990740998584. All five two-colour
histograms, k = 1 to 5, now match the external ones from two implementations written to different
designs, so the agreement with that repository is a confirmation of this work and not the source of
the number. [measured]

The total over the whole box is 216,439,582,470 steps, and it is not the sum of the onsets, which is
142,621,343,688. It is the steps actually executed, because a run may not stop before its onset plus
2,184, that is 21 periods, 20 verified and one to compare, and it stops at the first step at or after
that where the 20-cell escape margin holds. The tail averages 2,199.955 steps per configuration,
floored at 2,184 by construction, with a largest observed of 2,712. The external repository's total is
the same quantity under the same convention, and that makes the agreement a stronger check than the
histograms alone: a stopping rule that fired a step early or late on average would diverge here even
with identical histograms. [measured]

## What the family is not

The highway conjecture quantifies over every finite configuration. Nothing in this part does. The
runs above are clouds at one density, with the ant at the centre, at half-widths from 8 to 4096,
plus six shapes and one unbounded wall. A run at a size nobody sampled, or a configuration shaped
unlike these six, is outside every claim in this part, and the two bounds that reach furthest, the
infinite cloud and the 41.8 million enumeration, are bounds and not proofs.

That is the family, stated on the front so it is not read as a caveat.

## Reproduction

Message ids: 1a26f9630f1908d8 (the baseline distribution), 1a26fb27ac518398 (the 100-runs-per-size
study and the infinite cloud), 1a26fea88c0850ca (the extra battery, which supplies the shape
families and the wall), 1a2703e70717b44e (the corridor sweep), 1a2703f69cabdd56 (the lag and the
certificates), 1a2707b2c330eacc (version 3, where the datasets are listed together).
Archives: the packages attached to each of those messages; the C simulator, `src/antx.c` and
`src/antsim.c` in the version 3 package with `ant.c` in the battery package of 1a26fea88c0850ca, and
the Python simulator `langton.py`, are the implementations used throughout, and the C detector
reproduces the Python one on every shared run.
Commands: `gcc -O2 -o antx src/antx.c -lm` for the sweeps, `python3 langton.py` for the small runs,
and `sh run_all.sh` in each package.
Where the numbers appear: the dataset table in version 3 section 4 and its run counts; the
repository figures in version 3 section 3, marked there as unreviewed.


# 28 The distribution, and the prelude that is real and useless

<p align="center">
  <img src="assets/chapters/ch28.jpg" alt="Chapter 28: The distribution, and the prelude that is real and useless — Stratum Research Group" width="720" />
</p>

This chapter establishes the shape of the onset distribution and settles whether the transient has a
usable precursor. The first is a baseline that every later chapter quotes. The second is a negative
with a specific and useful form: the precursor exists as a population average and cannot be used on
a single run.

## The distribution

10,000 independent runs, each a 50 per cent cloud with k drawn uniformly from 8 to 32, the ant at
the centre, step cap 20,000,000. Every run reached the highway and nothing was censored. [measured]

| statistic | value |
|---|---|
| minimum | 416 |
| first quartile | 4,576 |
| median | 9,464 |
| mean | 13,486 |
| third quartile | 17,992 |
| 90th percentile | 29,546 |
| 99th percentile | 63,025 |
| maximum | 155,376 |
| above 10^5 | 9 runs, 0.09 per cent |
| above 10^6 | 0 |

The distribution is wide and right skewed: the 99th percentile is 6.7 times the median, and the
spread does not narrow with size. Any conclusion drawn from one run per condition is worthless in
this regime, which is the single most useful methodological fact of the programme and the trap this
work fell into twice, one level up each time (chapter 30 and the corrections part).

The size dependence from the same campaign is weak: onset goes as cells to the 0.41 with a
correlation of 0.33, or as box side to the 0.83. [measured]

## The prelude

The question is whether the ant's recent local state predicts onset. The statistic is the fraction
of steps at which the 3 by 3 neighbourhood around the ant plus its heading has already appeared in
the previous 600 steps.

It rises before onset. The repeat rate sits at 0.32 until roughly 800 steps before onset, then
climbs: 0.333 at 832 steps before, 0.347 at 624, 0.390 at 416 and 0.451 at 312. [measured] The last
208 steps sit inside the detector's own definition, so they prove nothing.

Three findings make it useless as a signal.

The rise starts at the same distance in every onset bin, from transients under 4,000 to transients
over 32,000, so it is a fixed-distance precursor rather than the highway arriving early. Its
amplitude halves for long transients: +0.031 under 4,000 and +0.014 above 32,000. [measured]

The per-run spread of the same statistic is a standard deviation of 0.074, which is 2.5 times the
whole effect. [measured]

And tested as a live alarm, every threshold that catches the rise also fires a median 3,600 to
4,400 steps early in about 90 per cent of runs. [measured]

So the precursor is real as a population average and useless as a signal on one run. That is a
sharper statement than "no precursor", and it is the one the paper makes.

One earlier claim does not survive and is recorded here: a pilot reported the repeat rate rising
from 0.25 to 0.50 before onset. The baseline is 0.32 and the value 500 steps before onset is 0.356,
not 0.50; the 0.50 was a single-step sample on 8 runs. [measured]

## What this chapter does not establish

It does not establish that no precursor exists. It establishes that this one, measured this way, has
an amplitude smaller than its own run-to-run spread. A different statistic might do better, and
chapter 31 reports the one that looked like it did, and why it was size inference.

## Reproduction

Message ids: 1a26f9630f1908d8 (the 10,000 runs, the prelude and the pilot correction),
1a2707b2c330eacc (version 3 sections 5 and 10, where the same numbers are tabulated).
Archive: the onset package attached to 1a26f9630f1908d8, with the simulator, both validation
scripts and every run's JSON.
Commands: the package's run loop is in its run_all.sh; the validation scripts reproduce every onset
and every window count from the Python model, and one of them caught a ring-buffer bug that shifted
repeat counts by up to 6 per window.
Where the numbers appear: the onset report's distribution table and its prelude section; version 3
section 5 for the distribution and section 10 for the prelude.


# 29 The slope wave, and the infinite cloud

<p align="center">
  <img src="assets/chapters/ch29.jpg" alt="Chapter 29: The slope wave, and the infinite cloud — Stratum Research Group" width="720" />
</p>

This chapter establishes two things that closed lines of work. The apparent wave in the local onset
slope was sampling noise, and it was killed by running a hundred cases per size. And an infinite
cloud never highways, which is the limit of the clearance result of chapter 21 rather than an
anomaly.

## The wave

Earlier campaigns had reported the local slope of onset against size oscillating, with a dip of
-0.15 and spikes of 1.42 and 1.51, and the oscillation had been read as structure.

One hundred runs at each of k = 384, 512, 768, 1024 and 2048, which is 295,000 to 8.4 million black
cells: 500 runs, none censored and none walled. The local slopes come out 0.48, 0.84, 0.84 and 0.85,
all with overlapping intervals. [measured] The dip and the spikes do not come back.

They were sampling noise, and the arithmetic says why. Each earlier median came from 8 to 24 runs of
a distribution whose 90th percentile is more than twice its median, and the pilot medians were off
by up to a factor of 1.9 in an alternating pattern. Alternating errors in medians make alternating
errors in slopes, which is what a wave looks like.

## What replaced it

The real result is a decomposition, and it explains the whole sequence. Not one run in 800
highwayed inside its cloud. The road always forms 20 to 30 cells outside the edge of the material,
at every size from 144 black cells to 8.4 million. [measured] The ant's walk through the cloud is
diffusive, so the escape time goes as k squared, and the lag between leaving the cloud and building
the road is a flat 100,000 to 220,000 steps. A k-squared term plus a flat term is a smooth curve,
not a power law and not a sine.

## The infinite cloud

A configuration with no edge cannot be stored, so blackness was decided by hashing coordinates and
only the ant's footprint was kept. Five runs, three densities, eight billion ant steps in total.
[measured]

| density | seed | steps | onset | cells flipped | max distance from start |
|---|---|---|---|---|---|
| 0.50 | 12345 | 4,000,000,000 | none | 412,314,586 | 83,656 |
| 0.25 | 777 | 1,000,000,000 | none | 75,788,034 | 44,793 |
| 0.75 | 999 | 1,000,000,000 | none | 70,527,316 | 26,678 |
| 0.50 | 424242 | 1,000,000,000 | none | 102,312,496 | 35,632 |
| 0.50 | 8675309 | 1,000,000,000 | none | 96,064,062 | 26,481 |

The detector never fired. That is a hard bound and not a theorem: the correct statement is "no
highway within four billion steps at density 0.5", not "never". [bound]

Chapter 21 makes it a sharper statement than either version could make alone. A road cannot run with
less than 10 cells of clear plane, and an infinite cloud has none, so the infinite case is not a
counterexample to anything: it is the limit of the same rule, and the limit is the one place the
road cannot be built.

## Validation

The C detector matches the Python detector exactly on five shared clouds, on onset, step count,
escape flag and maximum distance. [measured] The solid block reproduces at 10,088 with 800 cells
flipped, which is the blank-plane onset one detector period later than the figure quoted
elsewhere, and the small-cloud medians bracket the 9,464 of chapter 28.

## What this chapter does not establish

It does not establish that no infinite configuration ever highways, only that these five did not
within their caps. And it does not establish the slope asymptotically: the local slopes at the
largest sizes are consistent with settling near 0.85 and with climbing toward 1.0, and chapter 32's
decomposition is what the paper offers instead of a slope.

## Reproduction

Message ids: 1a26fb27ac518398 (the 500 runs, the infinite cloud, and the validation),
1a2707b2c330eacc (version 3 sections 5, 7 and 10, where the same numbers are tabulated).
Archive: the attachments of 1a26fb27ac518398, with the C source, the full tables and all 500 onsets.
Commands: `gcc -O2 -o antwave antwave.c -lm` for this package's own simulator, which is what the 500
runs and the infinite cloud were made with, then the run loop recorded in section 9 of its report;
the infinite cloud is the hashed-coordinate build in the same source, with the seeds as tabulated.
The version 3 package's `src/antx.c` and the battery package's `ant.c` are the same detector written
for the other campaigns.
Where the numbers appear: the package report sections 1 and 6 (the slopes, the outside-the-material
result), and the infinite-cloud section with the five rows above.


# 30 The extra battery, and what broke

<p align="center">
  <img src="assets/chapters/ch30.jpg" alt="Chapter 30: The extra battery, and what broke — Stratum Research Group" width="720" />
</p>

This chapter establishes what a deliberate attempt to break the highway programme's own results
found. Ten tests plus one extension, 1,850 runs, about six billion ant steps, with each test's
prediction frozen to disk before the run and the hashes recorded. [measured]

Four results broke, four held, and the detector turned out to be better than the paper claimed. This
is the chapter the corrections part draws on most.

## What broke

The 22-cell exit distance is the clearance the road needs, not just where it happens to form. In a
corridor narrower than about 20 cells of clear plane the highway never forms in 40 runs; the fraction
that do rises from 0 to 1 between a 14 and a 28 cell margin, and above 28 it forms at the same time
as on the open plane. [measured] Chapter 21 turns this into a theorem and attributes the 19 correctly.

The cage exponent is not a property of the ant. It is 3.0 for clouds of half-width 8 and falls to
2.0 by 512. The earlier paper's 2.27 was measured at half-widths 32 to 96, which is one point on
that curve, and at the radii the escape actually uses the exponent is 2.0, which closes the gap the
earlier paper flagged between 2.27 and the measured onset slope. [measured]

The median wait at a ring is 6 steps at every radius from 10 to 530. Only the tail grows, and its
index falls below 1, so the mean waits quoted earlier are not stable estimates of anything.
[measured]

And the plus-one radius increment, reported as 495 events with no exception, is a tautology: a pure
random walk with no rule and no material produces 16,440 of them. [measured] It is a theorem of the
Chebyshev metric, not of the ant, and chapter 8 of the draft demoted it to a remark for that reason.

## What held

The exit distance across five shape families and against an unbounded wall. The diffusive escape
term over five doublings of size. The additive decomposition extrapolated to half-width 8,192 within
0.3 per cent. And the absence of any usable precursor. [measured]

## The detector is better than claimed

Ninety of ninety cloud runs pass a 20-period read-pattern certificate, which retires most of the
caveat the earlier draft carried about the detector's periodicity test. [measured]

That is a case where the battery improved a result rather than breaking one, and it is recorded here
because a falsification programme that only reports the breakages is telling half the story.

## Why this chapter sits in the middle of Part V

Because the four breakages are the reason the later chapters are shaped as they are. Chapter 21
attributes the clearance, chapter 32 gives the exponent curve as a curve, and the dwell result is
why the cage is described as a sum dominated by rare waits rather than as a ring-by-ring cost. A
reader who skips this chapter will find those chapters making corrections to results they have not
seen.

## What this chapter does not establish

It does not establish that the four surviving results are right. It establishes that they were
attacked with frozen predictions and did not break, which is a weaker claim and the strongest one
available at this sample size.

## Reproduction

Message id: 1a26fea88c0850ca (the ten tests, the extension, the frozen predictions and their
hashes).
Archive: the zip attached to that message, with the simulator, both analysis scripts, the frozen
predictions with their hashes, and every run's JSON.
Commands: `sh run_all.sh` in the package runs the ten tests and the extension; the predictions were
written to disk before the runs, and their hashes are in the report and in the zip.
Where the numbers appear: the numbered txt, one section per test, with each test's prediction stated
before its result.


# 31 The bounded active core is false

<p align="center">
  <img src="assets/chapters/ch31.jpg" alt="Chapter 31: The bounded active core is false — Stratum Research Group" width="720" />
</p>

This chapter establishes a negative with content. The idea was that the ant's future depends on a
bounded region behind it, which would give the transient a finite state description. The per-state
version of that is true and useless. The version that would do work is false, twice over, and the
chapter gives both failures with their exponents.

## The quantity

Define the active-core depth A as the largest distance behind the ant's travel frontier from which
the future still reads a cell, measured along the actual drift direction, horizon free. [measured]

A is finite and converges for every configuration measured, so the per-state version of the lemma is
true. It is also implied by the conjecture, which makes it useless as a step toward the conjecture.
The version with content is a bound that does not depend on the state, and that is false.

## Failure one: it grows with the transient

A grows as onset to the 0.541, standard error 0.014, r squared 0.897, over 180 configurations with k
from 4 to 128 and onsets from 229 to 277,566. [measured] A separate 40-configuration run gave 0.525
with a standard error of 0.023.

At matched onset near 20,000, small configurations with k at most 8 give a median A of 68 and large
ones with k at least 64 give 148. Two configurations with the same transient length differ by a
factor of 2.2 because their starting objects differ in size. [measured]

## Failure two: subtracting the size does not leave a bound

For large k, A is capped by the starting object's own extent along the drift axis: at k = 128 the
median ratio of A to that extent is 0.64, and A is at or below the extent in 55 of 60 configurations
with k at least 64. [measured] That looks like the escape the lemma needed.

It is not. Subtracting the extent leaves a residual that grows. [measured]

| k | residual against onset | standard error | r squared |
|---|---|---|---|
| 4 | 0.664 | 0.046 | 0.885 |
| 5 | 0.543 | 0.010 | 0.881 |
| 7 | 0.632 | 0.017 | 0.774 |
| 8 | 0.877 | 0.148 | 0.603 |
| 16 | 1.045 | 0.327 | 0.362 |
| 32 and above | not fittable, the residual is 0 in most rows | | |

The pooled residual looks flat, at onset to the -0.025 with r squared 0.001, and that number is a
trap. The pooled sample mixes small configurations, where the extent is a handful of cells and
nearly all of A is residual, with large blobs, where the extent dominates and the residual is zero.
The large blobs are the ones with long onsets, so they cancel the growth. Within a fixed k the
residual grows at every k where it is measurable, and at k = 5 the extent is a fixed 7 cells, so the
residual is almost all of A.

So the statement that the core is bounded by the starting object plus a constant is false, and the
sample maximum of 133 is a sample maximum, not a bound.

## What is bounded

The fixed-lookahead version. Truncating every cell further than R from the ant and asking whether
the next K steps change gives a dependency window of 7 cells median and 48 worst, and that window
does not grow as K goes from 500 to 50,000. [measured]

So the dependency window is bounded for any practical lookahead and unbounded over the actual
future, and the lemma needed the second. That distinction is the result.

## Three further routes that failed

No fixed lookahead bound: the influence radius, the largest distance from the ant to a black cell
visited within the next K steps, is 5 to 7 at onset and flat in K, because the highway is a band
about 10 cells wide; during the transient it is 42 and flat for k = 64 but 366 and still growing for
k = 768. [measured]

No small gateway set: distinct entry states at neighbourhood radius 2 number 85 over 200 onsets, and
89 at radius 3, and the count grows with the sample, so there is no small enumerable set of states
the ant must pass through. [measured]

No local gradient in onset: hill climbing with 1 to 3 cell mutations and random restarts, 3,400
evaluations in 5 by 5 boxes, found a best onset of 53,770, while random sampling at 3,000 draws
reached 131,699, which is 15.8 per evaluation against 43.9. [measured]

And a round decomposition with no scale structure: cutting the transient at reversals of the
along-track coordinate gives 4,989 segments with median length 2 and mean 2.00, which is noise; and
cutting at returns to territory last visited more than 50, 200 or 1,000 steps ago gives 3,321, 2,466
and 1,344 rounds whose lengths show no scale structure. [measured]

## What this chapter does not establish

It does not establish that no bounded description of the transient exists. It establishes that the
active-core version is false, and that the four other routes tried came back empty, each with its
bound stated.

## Reproduction

Message ids: 1a26f4f566dfd4e3 (A against onset, the size dependence and the cap by extent),
1a26f509dbbc6217 (the residual test, 980 configurations), 1a26f4cf1598c925 (the fixed-lookahead
window, the gateway set and the round decomposition), 1a26fea88c0850ca (the targeted search and the
tail extrapolation).
Archives: the packages attached to each message; the residual test is section 3.6 of the 547-line
results txt attached to 1a26f509dbbc6217, computed on 830 random small configurations and 150
density-0.5 blobs.
Commands: the residual is computed from the run files already in the package, with no new runs; the
fits are ordinary least squares on log onset, as recorded in the txt.
Where the numbers appear: the results txt of each message, section 3.6 for the residual and the
negatives section for the rest.


# 32 The lag, the threshold sweep, and the certificate's rate

<p align="center">
  <img src="assets/chapters/ch32.jpg" alt="Chapter 32: The lag, the threshold sweep, and the certificate's rate — Stratum Research Group" width="720" />
</p>

This chapter closes Part V with the three measurements that turned open questions into statements
about a mixture, a decomposition and a rate. None of them settles the question it started from, and
each says what it settled instead.

## The lag is not one quantity

The lag is onset minus first exit, per run, with the programme's own detector and its convention for
both terms. It is a per-run difference, not the difference of two medians, and that distinction
matters more than expected.

| k | runs | median onset | median lag | lag q10 | lag q90 | P(lag under 50,000) |
|---|---|---|---|---|---|---|
| 4,096 | 841 | 13,011,336 | 259,690 | 6,427 | 6,647,346 | 0.263 |
| 8,192 | 387 | 50,128,520 | 363,135 | 7,657 | 20,734,636 | 0.274 |
| 16,384 | 50 | 165,050,600 | 339,200 | 6,407 | 3,713,426 | 0.280 |

[measured] About a quarter of runs at every size leave the material and build the road within 50,000
steps, and the proportion does not move outside its interval across a factor of four in k. The runs
that take longer take very much longer, and it is that tail, not the typical run, that moves the
median and that makes the mean meaningless: the mean lag at k = 16,384 is 4,909,649 steps over 50
runs, 14 times the median, and it is a few runs rather than an average of anything.

The median is still not resolved and the interval says why. The median lag ratio between k = 8192 and
k = 4096 is 1.40 with a 95 per cent interval of 0.96 to 1.99, and the 973 runs added in the last
campaign moved the bootstrap log half width from 0.62 to 0.36 without separating growth from no
growth. The two-sample Kolmogorov-Smirnov statistic is 0.078 against a 5 per cent critical value of
0.083, so the two distributions are not distinguishable either.

One warning against reading any single sample of this quantity: the k = 16,384 median lag was 638,430
on the first 25 seeds and 339,200 on all 50, and both are inside the interval the first 25 produced.

So the question is restated rather than answered. What is open is the mixing weight between a fast
mode that is size-independent and a tail that grows, and the threshold proportions are the better
instrument for it. [open]

## The threshold is the road plus the detector

The corridor instrument: a 50 per cent cloud of half-width k on a torus of side 2k+2m, so m cells of
clear plane each side, the same seeds across m within a size, so the comparison is paired in the
material. 5,340 corridor runs over seven sizes and 1,260 open-plane controls, with the longest run
of consistent period pairs recorded rather than stopping at the first six, so one set of runs answers
every detection requirement at once. [measured]

Every extra period of consistency a detector demands costs 1.88 cells of clearance. The clearance
report prints two spreads and they are different statistics: the mean slope over the seven sizes has
a standard deviation of 0.07 across them, and the k = 512 fit alone has a standard deviation of 0.065
with a standard error of 0.025. The slope is the highway's own drift of 2 cells per axis per period
less the small chance of an earlier lucky coincidence carrying a pair.

At the six-pair detector the 50 per cent point falls 23.14, 21.40, 19.44, 19.09, 18.80, 18.33 and
17.92 cells for k = 8 to 512. A power-law fit gives a limit of 17.73 cells with a 95 per cent
interval of 16.72 to 18.30, an unweighted refit gives 17.76, and a 1 over log k form gives 15.28. The
limit is model-dependent at the 2-cell level; the decomposition is not, because the slope is measured
directly at every size.

The cross-check against the theorem of chapter 21 is the weakest detection, two consecutive period
pairs, extrapolated to infinite material: 9.61 cells with an interval of 8.00 to 10.30, against a
proved bound of 10.0, an agreement within about half a cell and marginally below rather than above.

## What the certificate catches, and what it misses

After the detector fires, the run continues for 200 further periods and the last 21 are checked for
an identical read pattern and a displacement that is exactly m times the one-period drift. The count
is right: 819 of 820 size-study runs pass, and the one failure is k = 4096, seed 7058, certificate 0,
onset 9,450,272, reproduced separately on a fresh build, with a cycle present again 2,000 periods
after detection. So the run does have a highway and the detector declared it early on a six-period
positional coincidence. [measured]

On configurations with no possible highway: 500 forced certificate evaluations at fixed times, 0
passes, with an exact 95 per cent upper bound of 0.74 per cent per evaluation; and 270 detector runs
with no possible highway, 0 fires, upper bound 1.4 per cent. [measured] Those are exact bounds for a
binomial with zero successes, not approximations.

A pass is not withdrawn: 200 of 200 runs still pass at 2,000 periods and 50 of 50 at 5,000, horizons
10 and 25 times the certificate's own window. And the detector's own rate at large k is 841 of 841,
387 of 387 and 50 of 50 across the lag campaign, so the one failure in the programme is the only
case, and the rate at k = 4096 falls from about 1 in 120 to 1 in 961.

Two of the negatives used in that study were not negatives and the correction belongs here. A solid
block of side 600 builds its highway at about 10,088 steps, so it is a negative only in the window
before that; and clouds of half-width 1, 2 and 3 build theirs in about 2,236, 2,184 and 1,404 steps
in ten runs each, so at a 200,000-step cap they are not negatives at all. The published counts do
not move, because the runs scored were scored inside the window where the claim holds, but what the
claim is has changed: the certificate's zero is over a defined window. [measured]

## What this chapter does not establish

It does not settle the lag median, and it does not claim the 17.73-cell limit is the threshold: a
different fit gives 15.28 and the theorem gives 10.0. It does not claim the certificate proves
permanence, and chapter 21 says what it does certify instead.

## Reproduction

Message ids: 1a2703f69cabdd56 (the lag campaign and the certificate's false-positive study),
1a2703e70717b44e (the corridor sweep and the proof), 1a2707b2c330eacc (version 3 sections 6.3 and
9, where the tables are consolidated).
Archives: langton-lag-cert-2026-12-13.zip with every script, the job list and all 2,021 runs as JSON;
the clearance package with 5,340 corridor runs and 1,260 controls.
Commands: `sh run_all.sh` in each package; the certificate is evaluated with the `--certat` flag of
the C detector, `src/antx.c` in the version 3 package or `ant.c` in the battery package, at fixed
times, and the corridor sweep is the maxstreak run recorded in the clearance package.
Where the numbers appear: the lag and certificate report (the lag table, the ratio and its interval,
the 0 of 500 and 0 of 270 with their ceilings); the clearance report (the r-slope table and the
17.73 limit); version 3 section 12 for the accounting of both.


# 33 Yesterday's findings under today's conditions

<p align="center">
  <img src="assets/chapters/ch33.jpg" alt="Chapter 33: Yesterday's findings under today's conditions — Stratum Research Group" width="720" />
</p>

The programme ran over two days, and the chapters before this one report the first day's results in
the conditions of the first day. That leaves the question any reader should ask of a two-day
programme: which of those findings are findings about the ant, and which were findings about that
afternoon's box, that afternoon's script, or that afternoon's sample.

This chapter answers it by doing the middle step the programme was missing. Every result of
13 December that carries a claim is re-run on the 14 December box, and then re-tested over the
14 December dataset. Three verdicts are possible and each one is stated where it applies: the
finding **survived** (the number comes back, to the last printed digit), it was a **one-off** (it
does not come back and the cause is named), or it was **never tested** (the campaign did not fit and
is claimed by nobody). Nothing in this chapter is a caveat attached to the earlier chapters. It is
evidence about them.

## How the re-test was run

One rule: the same source file from the 13 December package, the same seeds, the documented
command, no edits. Where the output is a file, the comparison is byte for byte. Where the output is
a statistic, the 13 December report's own printed table is the standard, and a number counts as
reproduced only when it matches to the last digit the report printed. A near miss is reported as a
miss.

| what was re-run | source | command | wall time here |
| --- | --- | --- | --- |
| the 10,000-run onset and prelude study | ant10k.c, message 1a26f9630f1908d8 | `gcc -O2 -o ant10k ant10k.c -lm` then `./ant10k 10000 20000000 runs.csv windows.csv` | 5.3 s |
| the 500-run size sweep and the identity checks | antwave.c, message 1a26fb27ac518398 | the five-size loop of that report's section 9, 100 runs per size, then `./antwave grid 500 42 200000000 1.0` and `./antwave inf 1.0 5 2000000` | 13.7 s |
| the small-cloud cross-check | antwave.c, section 6.4 loop | for k in 8 16 32, seeds 2000000 + 100k + r, 100 runs each | 0.2 s |
| the rebuilt gate | ant_gate.py and the gate archive, message 1a2708d4aa0246eb | `python3 run_all.py` | 0.06 s |
| the small end of the size relation | the onset reference repository, message 1a2761be477cfd69 | `python3` over `out/val_k4_records.csv` | 0.3 s |

## What survived

The 10,000-run study comes back on every number it printed. All ten of its distribution figures, the
nine histogram bins, the fraction above 1e4, and the count above 1e5:

| | 13 December | re-run |
| --- | --- | --- |
| min | 416 | 416 |
| q1 | 4,576 | 4,576 |
| median | 9,464 | 9,464 |
| q3 | 17,992 | 17,992 |
| mean | 13,486 | 13,485.846 |
| sd | 13,078 | 13,077.209 |
| p90 | 29,546 | 29,546.4 |
| p99 | 63,025 | 63,025.04 |
| max | 155,376 | 155,376 |
| above 1e4 | 4,781 | 4,781 |
| above 1e5 | 9 | 9 |
| nine histogram bins | 192 / 636 / 1,333 / 2,164 / 2,718 / 2,120 / 742 / 92 / 3 | identical, bin for bin |

The one apparent difference is the sd, and it is a definition rather than a discrepancy. The same
ten thousand onsets give 13,077.209 as a population sd and 13,077.863 as a sample sd; the
13 December report printed the sample figure rounded, 13,078, and the re-run printed the population
figure rounded, 13,077. Both are the same data. Nothing else in the table differs at all.

The prelude table reproduces to four decimals at every distance the report printed, and so does the
alarm built on it:

| distance before onset | repeat rate, 13 December | repeat rate, re-run |
| --- | --- | --- |
| -936 | 0.3333 | 0.3333 |
| -832 | 0.3332 | 0.3332 |
| -728 | 0.3377 | 0.3377 |
| -624 | 0.3468 | 0.3468 |
| -520 | 0.3560 | 0.3560 |
| -416 | 0.3895 | 0.3895 |
| -312 | 0.4505 | 0.4505 |
| -208 | 0.5216 | 0.5216 |

The alarm at a window repeat rate above 0.40 fires in 10,000 of 10,000 runs with a median lead of
4,368 steps, exactly as recorded. [measured]

The 500-run size sweep reproduces on all 35 order statistics it printed, and on the fit:

| k | median onset | max onset |
| --- | --- | --- |
| 384 | 288,028 | 1,448,408 |
| 512 | 376,012 | 1,506,440 |
| 768 | 736,268 | 3,889,080 |
| 1,024 | 1,195,012 | 8,679,736 |
| 2,048 | 3,972,072 | 24,024,208 |

Pooled over the 500 runs, the re-run gives onset = 9.8 cells to the 0.8043, with a slope standard
error of 0.0284 and r squared 0.6165, against the report's 0.804 with a standard error of 0.028 and
r squared 0.617. [measured]

The solid-block identity reproduces on both paths: onset 10,088 at k = 500 and again at k = 1,000,
with a maximum distance of 31 and an 800-cell footprint, and the hashed infinite plane gives the same
10,088 and the same 800 cells through a different code path. [measured]

The rebuilt gate reproduces completely. Its footprint is 616 cells, 123 of them heading right. AND
holds on 4 of 4 input pairs with 124, 124, 132 and 224 steps to exit; NOT holds on 2 of 2 with 76 and
48 steps; NAND holds on 4 of 4 through the AND-to-NOT composition. The archive prints arrival counts
under a header that says steps to exit: the ant arrives at the exit cell one step before it leaves
through it, so the archive's 123, 131 and 223 are arrivals and 124, 132 and 224 are the exit counts
used in chapters 8, 9 and 36. Rebuilding the gate writes
`results.json` and `gate_grids.json` byte identical to the archived copies, the same md5
`5b7afa36ee9822f1b7708be17953cbf4` for the first. [measured]

One line of the re-test was not made here. The comparison of 33 archived per-script logs, of which 30
come back byte identical once runtime strings are normalised, needs every archive open at once and
was run by the check rather than in this chapter. It is the only figure in this section that this
chapter does not itself carry, and the check's comparison is not in the archive either, so the figure
is quoted as the check reported it and not as a number measured here. [open: it becomes measured when
the 33 logs and the check's comparison are archived together]

## What did not come back, and why

One set fails, and it is a single table: the small-cloud cross-check at section 6.4 of the wave
report. It records medians of 4,472, 8,528 and 13,208 at k = 8, 16 and 32. The documented command
gives 4,420, 8,372 and 13,052. No neighbouring seed convention lands on the recorded numbers.

The cause is in the same report, and it is not a mystery. Section 6.4 is described there as a
cross-check on that morning's runs, and the same report records that a bug in the cloud generator was
found after the morning's work: the generator ignored its density argument and always built a 50 per
cent cloud. The 500 large-cloud runs were rerun after that fix, and they reproduce. The small-cloud
table was not rerun, so it is a pre-fix table rather than a claim that failed. [measured]

It carries no claim of its own, and that is why the failure costs nothing. The table existed to
bracket the 10,000-run median from below, and all three re-run medians do bracket it: 4,420, 8,372
and 13,052 sit under and over 9,464 in the same pattern the recorded numbers did. The bracket holds;
the third significant digit in that one table does not, and the paper uses the bracket only.

## Two gaps, both heuristic

Two figures in the prelude study depend on a baseline window that was never pinned, and both are
marked heuristic here rather than measured.

The per-run spread of the repeat rate is one. The report gives a baseline mean of 0.318 with a
standard deviation of 0.074. Taking the baseline as every window at a distance of 936 steps or more
before onset gives a mean of 0.310 and a standard deviation of 0.055 on the same runs. The window
choice moves the spread by a third, so the spread is not a number this programme can quote as
measured; it is a number that follows from a choice.

The count of runs that fire early is the other, 8,824 of 9,523 against 8,913 in the two window
choices. It moves for the same reason.

What does not move is the statistic the chapter's argument actually uses. The pooled table above is
identical at every distance under either baseline, because it is pooled over runs rather than
normalised per run, and the alarm at 0.40 fires in 10,000 of 10,000 with a median lead of 4,368
under both. So the finding stands where it is stated and the two derived counts are labelled as what
they are: heuristic, and dependent on a choice the record does not fix. [measured for the pooled
table and the alarm; heuristic for the spread and the early-firing counts]

## Four campaigns not tested

Four of the thirteen chapters' campaigns did not fit the box and are untested rather than passed:
the clearance campaign, the lag and certificate study, the extra battery, and the infinite cloud.
Untested is not a weaker kind of passed, and the paper does not treat it as one. The numbers in those
chapters stand on their 13 December packages, which are archived and checkable, and they have not
been re-derived under today's conditions.

The infinite-cloud program is the one place where the distinction needs care. Its plane identity path
was re-run here, 800 cells and onset 10,088, and it agrees. That path is a one-run identity check.
The campaign itself is the multi-billion-step set of five runs at four densities, and that is what
was not run.

## The same findings over today's dataset

The second half of the middle step is the harder one, because the 14 December dataset samples a
different region of the problem. The highway programme measured clouds from k = 8 to k = 32 and
sampled rules at 200 per dimension. The reference dataset enumerates every colouring of a box up to
4 by 4, which is 65,536 configurations at two colours, and computes its statistics over the whole
population rather than a sample. Only one figure is directly diffable between the two, and the rest
are the same questions asked exactly.

The one direct comparison is the smallest box. The 13 December appendix gives the empty-grid onset as
9,977 steps counted in the turn trace, or 9,978 when the count starts at the first periodic step.
Today's exhaustive enumeration gives a maximum of 9,978 for k = 1. That is one event counted from two
starting points, not a disagreement, and it moves no slope. [measured]

The size relation at the small end is where the new dataset says something the old one could not.
Regressing onset on the number of black cells over all 65,536 two-colour 4 by 4 configurations gives
49.97 steps per black cell with a correlation of 0.01768 and r squared 0.000313, against a mean onset
of 3,797.995 and a standard deviation of 5,652.872. So over this box a black cell is worth fifty steps
on a mean of 3,798, and the correlation accounts for three hundredths of one per cent of the variance.
The size correlation is essentially absent at the small end. Yesterday's sampled exponent of 0.41 over
clouds of 289 to 4,225 cells is a statement about a different range, and the two do not conflict: the
small end is where the escape time is short compared with the lag, which is what chapter 32's
accounting already says. [measured]

No local gradient becomes exact. Morris over the whole population gives a mean absolute elementary
effect of 4,330 to 4,568 by cell, 4,428 averaged over the sixteen cells, against a mean onset of
3,798, with a mean effect of about zero for every cell: flipping one cell moves the onset by about as
much as the onset itself, in either direction. The 14 December report prints 4,378 for this figure,
which is the value of the cell at (-2,-2) rather than the sixteen-cell mean; the mean is 4,428, and
the sentence is unchanged either way. [measured]

No static pattern becomes exact. The sum of the exact first-order Sobol indices is 0.0034, which is
0.34 per cent, or 108,647 of the 31,954,959 steps squared of onset variance, coming from single cells.
The largest single cell accounts for 0.00085, or 27,162, and the largest pair interaction for 0.00035.
No cell and no pair decides an onset. PCA is degenerate by construction: every eigenvalue is 0.25 and
every component is one cell, so there is no linear direction in configuration space that points at a
long onset. [measured]

## The colour ladder, colour by colour

The same enumeration machinery was then run up the ladder of colour counts, and the ladder is the
result: each step costs a rule family its ability to settle, and by five colours almost nothing is
left. [measured]

- Two colours, rule RL, k = 1 to 5: 2, 16, 512, 65,536 and 33,554,432 configurations, every one
  certifying, with maxima of 9,978, 11,386, 43,264, 119,673 and 233,232 steps.
- Three colours, all eight rules, k = 1 to 3: only RRL and its mirror LLR ever build a highway, and
  they do it on every configuration, onsets 0 to 3,383; the other six never become periodic within
  20,000 steps.
- Four colours, all sixteen rules screened at k = 1 and 2 and the six that settle then run at k = 3:
  RRRL and LLLR certify 260,142 of 262,144 at k = 3, and RLRL and LRLR 158,720.
- Five colours, all thirty-two rules screened at k = 1 and 2 and both that settle then run at k = 3:
  only RRRRL and its mirror LLLLR ever settle, 625 of 625 at k = 2 with period 68; RRRRR and LLLLL
  never travel; the other twenty-eight never become periodic within 20,000 steps.

The five-colour row is the sharpest negative in the ladder, and the screen behind it is one line per
rule rather than an assertion: RRRRL and LLLLR are the only two of the thirty-two with a certified
configuration at either size, 5 of 5 at k = 1 and 625 of 625 at k = 2, both with period 68; RRRRR and
LLLLL are non-travelling on all of them, turning the same way on every colour and spinning in a
four-cell loop for ever; and the other twenty-eight hit the 20,000-step cap on every configuration at
both sizes. That is why only those two were carried to k = 3, and the screen file makes the choice
checkable line by line. Both rules that do settle were then run over all 1,953,125 configurations at k = 3, every one
certified, with onsets from 0 to 14,151, and the two histograms are identical to each other by
SHA-256, 74aa5381ed65fe0e66e7818cd226ab7c8a6088e6dac53daab31563245e8880b0. [measured]

## What the two halves together say

Three of yesterday's findings were findings about the ant and not about the box. The onset
distribution, the pooled prelude and its alarm, and the size relation over the large-cloud range all
come back to the digit on different hardware, from source, with the documented commands. The gate
rebuild comes back to the byte. That is what a reader should require before treating a two-day
programme's numbers as properties of the automaton, and this programme meets it.

One finding was a property of a morning's script and not of the ant: the small-cloud table, whose
cause is recorded in the same report that printed it. It is the only failure, it carries no claim,
and the bracket it was built for survives.

Two figures were never measurements at all: the per-run spread and the early-firing count, both
functions of a baseline window the record does not fix. They are marked heuristic wherever they
appear.

Four campaigns are simply not tested under today's conditions, and the paper says so rather than
implying otherwise.

And the new dataset turns three of the programme's sampled claims into exact ones, over a region
where the sampled claims could only be indicative: no local gradient, no static pattern, and a size
correlation that is flat at the small end. The one thing the new dataset cannot do is test the
large-cloud claims, because it enumerates small boxes, and its own largest box, two colours at
k = 5, is now finished: 33,554,432 configurations, every one certified, a maximum of 233,232 steps
at configuration 31,064,692 and a histogram byte-identical to the external one on SHA-256, so the
5 by 5 maximum is this work's own and the external repository confirms it rather than supplying it.
[measured] The two halves are complementary in exactly
the way the programme needed, and the joint statement is stronger than either half alone.

## Reproduction

Message ids: 1a26f9630f1908d8 (the 10,000-run study, with `ant10k.c` and
`ant-10k-prelude-results.txt`), 1a26fb27ac518398 (the 500-run sweep, with `antwave.c` and
`ant-wave-and-infinite-cloud-results.txt`), 1a2708d4aa0246eb (the rebuilt gate, with `ant_gate.py.txt`
and the gate archive), 1a2707b2c330eacc (version 3, whose appendix carries the 9,977), and
1a27616fc29660c3, 1a2761be477cfd69, 1a27636feff2f019 (the onset reference dataset: the email, the
report with the repository archive, and the first of the three part emails), 1a276517c7a00cea (the
completed two-colour k = 5 pass, with its histogram as a CSV and the updated report) and
1a27656bb99cecc6 (the five-colour pass: `five_colour_screen.txt` with all thirty-two rules at k = 1
and k = 2, the two k = 3 histograms, `ladder.py`, `manifest.json` and `checksums_five_colour.txt`).
The five-colour histograms are identical to each other at SHA-256
74aa5381ed65fe0e66e7818cd226ab7c8a6088e6dac53daab31563245e8880b0, which is the line to check first:
`sha256sum onset_hist_n5_k3_RRRRL.csv onset_hist_n5_k3_LLLLR.csv` returns that hash for both, and the
checksum file carries it alongside the sixteen per-chunk summaries.

Commands: the table at the head of this chapter. The 10,000-run study is `./ant10k 10000 20000000
runs.csv windows.csv`; the statistics are computed from `runs.csv` and `windows.csv` by nearest-rank
percentiles on the sorted onsets and by pooling the per-window repeat counts weighted by window size.
The sweep is the loop in section 9 of the wave report, `for k in 384 512 768 1024 2048` and
`for r in 1..100`, with seeds `1000000 + 100k + r`. The small-cloud set is the same loop with
`k in 8 16 32` and seeds `2000000 + 100k + r`. The gate is `python3 run_all.py` in the archive. The
small-end regression is a least-squares fit of `s` on the length of the `cells` list in
`out/val_k4_records.csv`.

Files: `runs.csv` and `windows.csv` from the 10,000-run program; `sweep.csv` and `small.csv` from the
sweep; `results.json` and `gate_grids.json` from the gate; `out/val_k4_records.csv`,
`results/tables_sobol_morris.txt` and `results/summary_all.txt` in the reference repository.

Where the numbers appear: the 10,000-run table and the prelude table in section 3 of
`ant-10k-prelude-results.txt`; the size table and the pooled fit in sections 4 and 5.1 of
`ant-wave-and-infinite-cloud-results.txt`; the small-cloud table in section 6.4 of the same report;
the gate truth tables in `results.json`; the small-end regression and the Sobol and Morris tables in
`tables_sobol_morris.txt` and `summary_all.txt`.


<div style="page-break-before: always"></div>

# 34 Open problems

<p align="center">
  <img src="assets/chapters/ch34.jpg" alt="Chapter 34: Open problems — Stratum Research Group" width="720" />
</p>

Each entry states what is open, what would settle it, and where the work stands. Nothing here is a
promise about what the next run will find.

## Design

A right-to-left gate drawn to the chaining rule, that is with (xe - x1) + (ye - r) odd. The test is
one line and the drawn library fails it on every mirrored or rotated gate. Settled by a redrawn body,
and it would remove the 92-step corridor per row that the working chain pays.

A sideways Copy: output port on its boundary, data path advancing in x, entry on the opposite
checkerboard colour from its pair-left cell. No gate in this paper does it, and chapter 11 says what
it must satisfy.

A collared gate drawn from scratch, beyond the 9 by 9 box and walk length 18 of chapter 14. The
search is bounded, not exhaustive; a design that needs fan-out should re-run it at the size it needs.

The Duplicate gate, which is drawn with its register strips visible and has never been digitised.

A fan-out gate as specified: one input pair, two output pairs at least 22 columns or 22 rows apart,
both written on the same walk. The target placements are input plus (1,42) or input plus (23,21).

## The machine in three dimensions

A ramp from the drawn gate's exit pose that leaves its top cell clear of the copy's entry. There are
14,958 ramps from that pose and 0 of 400 satisfy both placements, so what is missing is a corridor on
the spare layer, and on that layer both colour 0 and colour 1 turn the ant, so it has to be a designed
staircase.

A forward crossing over a region already consumed: 0 of 128 configurations and none in spot checks to
32 steps. The next thing to try is a longer trajectory, not a theorem.

A machine on both layers built from the drawn library. Not possible from the drawn exit pose under the
current bound, and the route through is the two problems above.

## The tape

A re-readable tape cheaper than 2^N cells. The injection floor says no in this geometry; what geometry
would allow it is not known.

A mark and restore pair for both bit values at three colours. None exists in the full k = 3 space; a
longer visit sequence than two is untested.

Addressing memory without the tree. The state bound is necessary and not sufficient, and what supplies
the addressing is open.

Five colours and above: the census sampled 20,000 of 3,200,000 rules, so a rare rule is not excluded.

## The substrate in higher dimensions

Dimensions 77 to 100, which the sweep has not reached. The saved files resume it and the tables
regenerate over the full range.

The cause of the decline with dimension: log d fits at r squared 0.846 and nothing here says why.
A predictor that beats dimension itself would be the start.

## The road

The lag's mixing weight: about a quarter of runs are fast at every size, the tail grows, and the
median sits on the boundary and is not worth more runs. The proportions are the better target.

The boarding residual: why the ant needs about 10.5 cells rather than 10.0, and why the residual is
0.6 cells at k = 512 and 2.8 at k = 8.

The exact threshold for a given detection rule. The 1.88 cells per required period is measured; an
argument for it is not.

Permanence from an arbitrary start, which is the highway conjecture. The one-black-cell case is proved
elsewhere; the general statement is open, and 820 runs or 41 million say nothing about the class.

## The constructor

The vertical advance's schedule: mechanism demonstrated, frames not reached, two candidate causes
each one run to test.

The retreats of Figures 47 and 48, and the construction of 7 and 8.

The parametric organs, the pulser first, at recorded k and u.

The schematic organs and CU as design, with the assembly labelled as an assembly rather than a
transcription.

Time doubling, which gates any large run and has two formulations that blow up.

## The multi-ant lattice

The second cause of the pair-bank failure: running each pair alone inside the bank also failed and it
is not isolated.

A schedule that holds the complement without a tight margin: with a loose schedule it held 11 of 16.

A register with both exits free, which is the only route to a symmetric carrier, and which is the
collar question again from the other side.


<div style="page-break-before: always"></div>

# 35 Corrections

<p align="center">
  <img src="assets/chapters/ch35.jpg" alt="Chapter 35: Corrections — Stratum Research Group" width="720" />
</p>

This part records every claim this programme made and then refuted, with the measurement that
refuted it and what replaced it. It is a part and not a footnote because the record is the evidence
that the rest of the paper was checked, and because several of these claims went out in good faith.

A claim is quoted as it was made. A refutation names the run, not the feeling.

## 35.1 The highway programme, 13 December

| claim | refuted by | replaced by |
|---|---|---|
| The 22-cell exit distance is where the road happens to form. | A corridor narrower than about 20 cells builds no highway in 40 runs; the fraction rises from 0 to 1 between a 14 and a 28 cell margin. | 10.0 cells is the road's own swept width; the other ~9 cells are the detector's requirement at 1.88 cells per period. |
| The cage exponent is 2.27. | The exponent is a curve, 2.996 at k = 8 falling to 1.98 to 2.08 for every size from 128 to 4096, and 2.0 at the escape radii. | An exponent that belongs to the cloud, not to the ant. |
| Each ring costs more than the last, with mean waits up to 1,489. | The median wait is 2 to 6 steps at every radius from 10 to 3,000, and the Hill index falls to 0.49, below 1. | The transient is a sum dominated by rare waits, and the mean does not converge. |
| The +1 radius increment, 495 events, no exception, is a finding. | A pure random walk with no rule and no material produces 16,440 of them. | A one-sentence remark: a theorem of the Chebyshev metric. |
| The active-core depth is bounded (the numbers in the programme's first attack document). | The depth grows with the transient, onset^0.44 with r squared 0.91 over 800 configurations, and the document's "41 at step 3,000" is horizon-contaminated. | A depth that grows, measured in chapter 31. |
| The active-core depth is 200 to 300 at onset 2e5. | k = 128 configurations reach 400 to 534 at onsets 198,000 to 277,566, rising monotonically. | Withdrawn. |
| Depth saturates near 120 to 180. | That is the initial extent capping the depth; at k = 128 the median ratio is 0.64. | A cap by the starting object's extent, and a residual that grows. |
| The residual is bounded, so the core is the object plus a constant. | The pooled flat fit is a mixing artefact; within every fixed k the residual grows, 0.543 to 1.045. | No bound of any shape. |
| The slope wave, a dip of -0.15 and spikes of 1.42 and 1.51. | 100 runs per size at five sizes give 0.48, 0.84, 0.84 and 0.85 with overlapping intervals. | Sampling noise, from medians of 8 to 24 runs of a distribution whose p90 is more than twice its median. |
| The prelude is usable per run, 0.25 to 0.50. | The baseline is 0.32, the value 500 steps out is 0.356, the 0.50 was a single-step sample on 8 runs, and the per-run spread is 2.5 times the effect. | A precursor real as a population average and useless on one run. |
| The 15-of-22 boarding phases is a discovery. | The literature check found Gathellier's proof that exactly 22 phases can board. | A confirmation of a published theorem from random data. |
| Most of the transient work is ours. | The literature check found the one-black-cell proof, the 22 phases, a 41.8 million configuration sweep and a confinement bound. | Four things survive: the exit-distance invariant, the cage account, the diffusive plus lag form, and the infinite-cloud bound. |
| The certificate certifies Langton's highway. | RRLL and RLLR pass it 10 of 10 with onset 104 as straight diagonal drifts that never read a cell. | It certifies periodic translation. For rule RL no number moves and the sentence changes. |
| The exit distance is 22 cells. | An independent implementation gives 32 to 34 cells, about ten periods later on the onset convention. | The invariance is the result, not the number. |
| The depth scale and the density are right. | A depth scale that was exactly half, and a density bug. | Both recorded as errors, neither quietly fixed. |
| 496 of the 516 translating 3D regimes start at step 0 with period 3 or less. | Three different counts over overlapping sets: 496 start at step 0, 344 reach a period of 3 or less, and 340 are both. The 13 December report fused them into one sentence. | Three counts, stated separately in chapter 5. |
| You have to run it, so there is no way to say what it will draw. | Undecidability of a class does not make every finite instance undecidable, and a run does not determine the rule. | Withdrawn; the generalised highway conjecture is false and the original is open. |

## 35.2 The gates and the machine, 14 December

| claim | refuted by | replaced by |
|---|---|---|
| Nobody has ever run the circuit construction. | The first rebuild failed on a transcription error; the second reproduced AND on all four cases. | The construction runs; the real gap is the right-to-left gate the paper says must be constructed and no figure shows. |
| The Copy gate does not copy. | A retained dashed break in the extraction; closed up, the same cells copy in 108 and 144 steps. | Copy copies, with corrected pitches 5.778 by 5.244 and 5.621 by 5.333 points. |
| The two-row NAND is a continuous ant between rows. | The second row was started by hand at (19,27) west, which violates the parity invariant. | The register hand-off is real; a continuous ant between those two rows cannot exist. |
| The corridor is one gadget short. | The target was never an ant state; 11,727 configurations and not one odd arrival. | Entry parity is a design constraint, and the corridor carries a continuous ant elsewhere. |
| A drawn gate body is shaped so the walk restores it. | One traversal leaves 50 of 123 AND body cells changed, 30 of 38 NOT, 46 of 76 Copy. | The library has no restoring structure; 227,898 legal walks per case found none. |
| Fan-out is missing. | No gate writes two registers from one input; the carry ant is value-asymmetric; no drawn gate can be collared; no collared gate was found drawn from scratch. | Fan-out is impossible in this geometry, with the fourth route a bound at 9 by 9 cells and length 18. |
| No ramp reaches the spare layer from the drawn exit pose. | The forbidden set had included the cells the ant wanders over after leaving the gate; correctly taken there are 14,958 ramps. | Ramps exist; the copy fails because the ramp's top cell sits beside the copy's entry, 0 of 400 satisfying both placements. |
| An isoclinic single generator reaches full rank. | A single generator has rank at most 2; the isoclinic generator is rank 2 with period 8 in all 49 even dimensions. | Rank d from one generator exists, through the d-cycle-with-a-sign, in odd d too, period 4d from 3 to 100. |

## 35.3 The constructor

| claim | refuted by | replaced by |
|---|---|---|
| The organs are all drawn cell for cell. | The counted inventory: 3 of 18 as printed, 7 schemas over parameters, 5 organ-level schematics, the constructor a block diagram. | The small organs are drawn cell for cell and the large ones are not, at every level. |
| Figures 39 and 41 are one drawing split across fragments and must be stitched. | Opened: 39(a) is an organ-level schematic with delays, 41(a) is boxes CO-1 to CO-4. Neither contains a cell. | The two largest organs are design, not transcription. |
| The fidelity boundary is that the constructor lacks a cell layout and the organs have one. | The boundary runs through the organs, not between the organs and the constructor. | The layer table of chapter 23. |
| The construction unit was never designed. | Pages 275-276 print the algorithm in full, in terms of the five arm operations, with the parameters off the tape. | The algorithm is printed; the cell-level machine that reads the tape and emits the sequences is not. |
| The stage-two run is a compute problem. | There is no configuration to run, so the pass condition cannot be attempted from the book at all. | A design problem first, with the 4.1 years an upper bound on this implementation and not a verdict. |

## 35.4 Dimensions, colour count and many ants

| claim | refuted by | replaced by |
|---|---|---|
| A spare layer makes destruction non-fatal. | A second pass along the consumed wire fails; a forward crossing over consumed ground in 0 of 128. | A spare layer changes where a later stage can sit, for three cells per crossing. |
| 5D and above will do better than 4D. | The trend is monotone down, 1.000 at d = 3 to 0.500 at d = 76. | Withdrawn on this sample. |
| The even-dimension deficit is a significant effect. | Even 0.5896 against odd 0.6299, permutation p = 0.0838, and the period-2 component p = 0.1832. | Real at d = 4 and 6 only, confined to the full-rank rules, and not to be built on. |
| A single visit reads a cell without destroying it, so a tape can be read repeatedly. | In the cyclic space the route never repeats at any k, 364 rules; where write-back is allowed the read exists but needs a mark and a restore, and a re-readable tape costs 2^N cells. | The destructive read is a property of the flip. |
| The mark makes the tape self-describing, so it can be restored in place. | On an eight-cell row, pass one marked all eight and touched 33 cells; pass two visited 33 and touched 1, and consumption went from 32 to 63. | The restore pass cannot retrace. |
| Three colours are enough for a mark and restore pair on both bit values. | A two-visit pair for both values needs four colours, 512 of 65,536 rules. | Three colours have none. |
| A merge cell can be set by the branch that arrives at it. | No cell at k = 2, 3 or 4 sends two entry headings to the same exit and is left the same colour for both. | The merge state has to differ by branch, and the corridor reads 2 of 2^N tapes. |
| More colours buy more usable capacity. | Usable density is 0.0, 1.0 and 1.585 bits per cell and saturates at four colours. | Capacity is capped by the turn group. |
| The role junction needs no body. | The junction cell flips, so the role alternates unless a body restores it. | A minimal body of two cells, each visited twice. |
| The ant-count factor's zero variance is a result. | It is an artefact of the harness. | The toolkit says so. |
| The earlier register census was complete. | 26 of 68 register-and-heading pairs are arrival headings; the other 42 have the approach cell inside a gate body. | A census that asks whether a heading is an arrival heading at all. |
| Two ants on one register give a carrier for both values. | 0 of 36 configurations give exactly one escape, and 0 of 512 over the four-cell geometry. | The pair read identifies the value by counting carriers and delivers the escaping value twice in both polarities. |
| A two-cell approach body can be made to survive a traversal. | The path is not ant-legal, and no drawn gate body restores itself. | No approach body of that form. |

## 35.5 The method note

Where a figure and the prose disagreed, the prose won, every time. Three cases decided it: the arm's
advance, where the drawing's arrow was misread at 600 dpi and the prose and the simulator agreed; the
AND gate, where the register box and the words under it put the bit on a different column than the
drawing's nearest cell; and the Copy gate, where the dashed break was a drawing break rather than a
lattice row.

The rule this paper follows is therefore: transcribe from the vector source where one exists, check
the truth table rather than the picture, and where the two disagree, run the simulator and let the
prose and the run settle it. A correction that comes from that procedure is recorded here rather than
folded silently into a later version.

## 35.6 The re-test, 14 December

The re-test in chapter 33 produced three rows of its own, all small and all recorded rather than
tidied away.

| claim | refuted by | replaced by |
|---|---|---|
| The small-cloud medians at k = 8, 16 and 32 are 4,472, 8,528 and 13,208. | The documented command on the 14 December box gives 4,420, 8,372 and 13,052. Section 6.4 of the same report says it is a cross-check on the morning's runs, and the morning's runs predate the cloud-generator fix the report records. | A pre-fix table. All three re-run medians still bracket the 10,000-run median of 9,464, which is all the table was for. |
| The mean absolute elementary effect is 4,378 steps. | The Morris table behind it gives 4,330 to 4,568 by cell, 4,428 over the sixteen cells; 4,378 is the row for the cell at (-2,-2). | 4,428, against a mean onset of 3,798. The sentence and the conclusion are unchanged. |
| The per-run spread of the repeat rate is sd 0.074, and 8,824 of 9,523 runs fire early. | Both depend on a baseline window the record never fixes: a baseline taken at 936 steps or more before onset gives sd 0.055 and a different early count. The pooled table and the alarm at 0.40 do not move. | Two figures marked heuristic wherever they appear; the pooled table and the alarm stand as measured. |

## Reproduction

Each row's refutation is in the message named in the chapter that carries the result. The 13 December
rows are in the packages attached to 1a26fea88c0850ca, 1a26f509dbbc6217, 1a26fb27ac518398,
1a26f9630f1908d8, 1a2703e70717b44e and 1a2703f69cabdd56. The 14 December rows are in
1a270757c70171a9, 1a2708d4aa0246eb, 1a274e9d69ae90f8, 1a274f1398d92e78, 1a27527d48f4da59,
1a27528ed06d0756, 1a275ab4c929f306, 1a275bcd237a5135, 1a275d3afaf5a8d2, 1a275ddc51ddbc96,
1a275e3e845ba282, 1a27628e9d8ee0b6, 1a275d9f08cbe394 and 1a275d9471f7e0a1. The constructor rows are in
1a275789f2fc752d and 1a27627f8e5a9c63. The dimension and colour rows are in 1a27580ea15460b3,
1a2762b8ca823551, 1a275aa51df3fefb, 1a275ae59dce5a61, 1a275ba6c85021bd, 1a275bb99e2c763e,
1a275d0aeb676771 and 1a275d3afaf5a8d2.


<div style="page-break-before: always"></div>

# 36 Reproduction, and the record

<p align="center">
  <img src="assets/chapters/ch36.jpg" alt="Chapter 36: Reproduction, and the record — Stratum Research Group" width="720" />
</p>

This chapter is the map a checker needs. Every chapter carries its own reproduction block; this one
gives the archives, the engines, the seeds and the message ids in one place so that a whole chapter
can be re-derived without reading the rest of the paper.

## The engines

Two simulators carry every number in the paper.

The two-state ant is `langton.py` for small runs and the C pair `src/antx.c` and `src/antsim.c` in
the version 3 package for sweeps, with `ant.c` in the battery package of 1a26fea88c0850ca, C99,
gcc -O2, about 230 lines, a bit grid over the plane with a hashed mode for the infinite cloud
and a `--certat` flag for the certificate. The two implementations agree on every shared run, and the C detector reproduces
the Python detector on onset, step count, escape flag and maximum distance.

The 29-state automaton is `vn29.py`, with `validate.py` and `validate2.py` for the thirteen
validations, `fig12.py`, `measure.py` and `toolkit.py` for the figure and compute work, and a
memoising block stepper that is exact against a dense stepper on 12 random configurations and on a
60-step growing construction.

## Seeds and caps

The two-state work uses no randomness except in the analyses, where the seed is 20261214. The
dimension sweep uses seed 20261214 keyed on d, 200 rules per dimension, 20,000 steps, period cap
2,000, with the budget runs at 60,000 and 200,000 steps and cap 5,000. The 29-state batteries use
seed 20261214 and no random configuration generation. The only sampled spaces in the paper are the
five-colour rule census, 20,000 of 3,200,000, and the 4D rule sample, 400 rules.

Step caps are quoted with their numbers wherever they matter: 20,000,000 for the onset distribution
and the size study, 1,500,000,000 for the lag campaign, 100,000 for the 3D census and 30,000 for the
fair-budget comparison, 200,000 for the 4D extension.

## The archives

| archive | what it carries | message id |
|---|---|---|
| langton.py, ant_census.py, ant_report.py, census.log, ant_results.png | the rule-space census and the damage test | 1a274c58e7a76e8e |
| r2l-gates zip, results.json | the symmetry variants and the register hand-off | 1a274e6aa6693135 |
| ant_gate.py.txt, the gate zip | the AND and NOT rebuilt from the vector preprint | 1a2708d4aa0246eb |
| antmachine.zip: chain_verify.py, machine.py, design.py, obstruction.py, antlib.py | the chain and its step decomposition, the accumulator, the design space, the ceiling | 1a275aac6eda6398 |
| lab.py, tape.py, returns.py, lattice.json, logs | the column tape and its consumption | 1a2757b1675bf6b3 |
| cross_package.zip | the Cross gate, the layouts and the 66-variant analysis | 1a2758770029b7d7 |
| antmachine.zip, obstruction.py, fanout.py, fanout2.py | the accumulator, the fold, the ceiling | 1a275aac6eda6398, 1a275ab4c929f306, 1a275ad18fb60546 |
| collared_and.py and log | the bounded collar search | 1a275bcd237a5135 |
| multiant.zip, pair-read and approach packages | many ants, the carry ant, dual rail, the bank | 1a275ba6c85021bd, 1a275d0aeb676771, 1a275d3afaf5a8d2, 1a275d918755d0e2 |
| colour and merge packages | the cyclic negative, the tree, the merge, the mark tape | 1a275aa51df3fefb, 1a275ae59dce5a61 |
| langton_hd_battery_2026-12-14.zip | the 3D census, the 4D sample, the stack, the climbing rules | 1a27580ea15460b3, 1a275ba8b45c2324, 1a275cc165b6148c |
| three-colour-lattice.zip | the mixed lattice and the ramp work | 1a275ddc51ddbc96, 1a275e3e845ba282 |
| sink_trap_package.zip | the dimension sweep, the budget test, the mechanism families | 1a2762b8ca823551 |
| onset, size-study, battery, clearance, lag packages | the whole of Part V | 1a26f9630f1908d8, 1a26fb27ac518398, 1a26fea88c0850ca, 1a2703e70717b44e, 1a2703f69cabdd56 |
| vn29_stage2_figure_fidelity.zip, vn29_subtlety_batteries.zip | the constructor, its batteries and the ledger | 1a27627f8e5a9c63, 1a2757e6d36f0077 |

## The message ids by chapter

1: 1a275789f2fc752d, 1a275da7e9c9d2bb. 2: 1a275789f2fc752d, 1a2757e6d36f0077. 3: 1a27628e9d8ee0b6,
1a27629a7f148dfb, 1a276288e103440f. 4: 1a275aa51df3fefb, 1a275ae59dce5a61, 1a275d3afaf5a8d2.
5: 1a27580ea15460b3, 1a2762b8ca823551, 1a275df016c871cc. 6: none, consolidates chapters 4, 5 and
16. 7: 1a2707b2c330eacc, 1a26f9630f1908d8, 1a2703f69cabdd56. 8: 1a2708d4aa0246eb, 1a2757b1675bf6b3,
1a274e6aa6693135, 1a274e9d69ae90f8, 1a274f1398d92e78, 1a2758770029b7d7. 9: 1a275aac6eda6398, 1a27527d48f4da59,
1a27528ed06d0756, 1a2756c1dce341dc. 10: 1a2757b1675bf6b3. 11: 1a2758770029b7d7. 12: 1a275aac6eda6398. 13:
1a275ab4c929f306, 1a275ad18fb60546. 14: 1a275aac6eda6398, 1a275ab4c929f306, 1a275ad18fb60546,
1a275bcd237a5135. 15: 1a275ba6c85021bd, 1a275bb99e2c763e, 1a275bc2494a7157, 1a275d0aeb676771,
1a275d3afaf5a8d2, 1a275d918755d0e2. 16: 1a27580ea15460b3, 1a275ba8b45c2324, 1a275cc165b6148c,
1a275ddc51ddbc96, 1a275e3e845ba282. 17: none, frames 4, 18 and 20. 18: 1a275aa51df3fefb,
1a275ae59dce5a61. 19: the theorem and closures of chapter 14, plus 1a2757b1675bf6b3 and
1a275aa51df3fefb. 20: 1a2703e70717b44e, 1a2709c35cccc1f5, 1a2707b2c330eacc, 1a275d3afaf5a8d2.
21: 1a2703e70717b44e, 1a2703f69cabdd56, 1a274c58e7a76e8e, 1a2707b2c330eacc. 22: 1a275789f2fc752d,
1a2757e6d36f0077. 23: 1a27627f8e5a9c63, 1a275d9f08cbe394, 1a275d9471f7e0a1, 1a275da7e9c9d2bb.
24: 1a276288e103440f, 1a27628e9d8ee0b6, 1a2762954e4080fc, 1a27629a7f148dfb, 1a275da7e9c9d2bb.
25: 1a27628e9d8ee0b6, 1a276288e103440f. 26: 1a275789f2fc752d, 1a27627f8e5a9c63, 1a27628e9d8ee0b6.
27: 1a26f9630f1908d8, 1a26fb27ac518398, 1a26fea88c0850ca, 1a2703e70717b44e, 1a2703f69cabdd56,
1a2707b2c330eacc. 28: 1a26f9630f1908d8, 1a2707b2c330eacc. 29: 1a26fb27ac518398, 1a2707b2c330eacc.
30: 1a26fea88c0850ca. 31: 1a26f4f566dfd4e3, 1a26f509dbbc6217, 1a26f4cf1598c925, 1a26fea88c0850ca.
32: 1a2703f69cabdd56, 1a2703e70717b44e, 1a2707b2c330eacc. 33: 1a26f9630f1908d8, 1a26fb27ac518398, 1a2708d4aa0246eb, 1a2707b2c330eacc, 1a27616fc29660c3,
1a2761be477cfd69, 1a27636feff2f019. 34 and 35: the union of the above. 36: this chapter.

## What a checker should do first

Three checks catch most of what can go wrong, and each is cheap. Rebuild the three gate truth tables with
`python3 verify.py` in the tape package of message 1a2757b1675bf6b3 and confirm AND 124/124/132/224,
NOT 76/48 and Copy 108/144 (chapter 8). Run `python3 chain_verify.py` inside `antmachine.zip`, message
1a275aac6eda6398, and confirm 292/292/300/364 with the step decomposition (chapter 9). Re-run the read set at all 104
phases and confirm 38 to 53 distinct cells and 10.000000 normal to the drift (chapter 20).

If those three hold, the substrate, the library and the tape are as described.


