---
title: "Where the ant builds its road"
subtitle: "Clearance, cage and transient in Langton's ant from finite material"
---

Version 2, 13 December 2026. Supersedes version 1 of the same date. A computational
programme compiled by Instinct for Nick Mynhardt.

---

## Abstract

Langton's ant is a two-state turmite on the square grid. Its path is proved unbounded for
every initial configuration, and it is conjectured, but not proved, that every configuration
with finitely many black cells eventually produces the periodic highway. This paper is about
the transient, not the conjecture.

Version 1 of this paper reported four new results. A falsification battery run after it went
out broke two of them and reduced a third to a tautology. This version is rebuilt on the
battery's measurements rather than patched around them, and every number whose meaning
changed has been measured again: 820 new runs from k = 128 to 4096, 1,400 new corridor and
control runs, and 820 new certificates.

**The lead result is a necessity test that version 1 did not have.** The road forms about 24
cells outside the material. That distance is not only where it forms; it is the clear plane
the road needs. Put a 50 per cent cloud in a corridor with m cells of clear plane on each
side and the fraction of runs that form a highway runs 0 of 60 at m = 4, 8, 10 and 12, 3 of
60 at 14, 17 of 60 at 18, 35 of 60 at 20, 55 of 60 at 24, and 60 of 60 at 26 and above. A
logistic fit puts the 50 per cent point at m = 19.3 cells (95 per cent interval 18.8 to 19.7).
Above the threshold the open-plane onset time is restored. The threshold is a property of the
road's geometry, not of the cloud: it is 22.5 cells at k = 8, 19.4 at k = 32 and 18.2 at
k = 128.

**The cage exponent belongs to the cloud, not to the ant.** Version 1 reported t ~ R^2.27 as a
constant. Measured across fourteen material sizes it is 2.996 at k = 8, 2.940 at 16, 2.795 at
24, 2.758 at 32, 2.423 at 48, 2.309 at 64, and then flat at 1.98 to 2.08 for every size from
128 to 4096. The 2.27 was one point on a falling curve. At the radii the escape uses the
exponent is 2.0, which predicts an onset growing as cells^1.0, and the gap version 1 flags as
unexplained closes.

**The dwell does not scale.** The median wait at a ring is 2 to 6 steps at every radius from
10 to 3,000, and 54 to 63 per cent of waits are 6 steps or fewer at every radius. The mean
rises from 34 to 4,048 and the Hill index falls from 0.97 to 0.49, below 1, so the mean does
not converge. Version 1's "each ring costs more than the last" is false for the typical ring
and is withdrawn. Version 1's "mean 1,489 at radius 41" was the largest few waits in a sample
of twelve divided by twelve.

**The plus-one radius increment is a theorem of the metric, not a measurement.** A pure random
walk with no rule and no material produces 16,440 of them. It is demoted to a remark.

**The 22 cells is two numbers 14 cells apart.** The maximum radius reached before onset is 24
to 26 cells past the edge; the ant's own position at onset is 10 to 11. Both are invariant
across 33.5 million cells. Version 1 quoted the first and described it as the second.

What survives, and is strengthened: the road forms outside the material in 820 of 820 runs
across six shapes and an unbounded wall; the escape is diffusive with first exit at k^1.92; an
additive escape-plus-lag form fits the medians from k = 512 to 4096 with r squared 0.994 and
extrapolates to k = 8192 within 5 per cent; there is no usable precursor, and the cage prefix
adds nothing beyond the size of the material it is escaping; and the detector's 20-period
read-pattern certificate passes in 819 of 820 runs, the one failure being a genuine detector
false positive that the certificate caught.

---

## 1. The rule, and what it does

A cell is white or black. An ant stands on a cell and faces one of four directions. At each
step it reads the colour of the cell it is on, turns right if the cell is white and left if it
is black, flips the cell, and steps forward one cell in its new heading. That is the whole
rule.

The rule was introduced by Christopher Langton in 1986, in a paper about artificial life, where
he called the object a "vant" and described the periodic path it eventually draws as "a
periodic, self-limited pathway". The word highway, the period 104, and the number 10,000 all
come later.

Started on an empty grid the ant does three things. For a few hundred steps it draws small
symmetric figures. Then for about ten thousand steps it scribbles an irregular blob with no
visible order. Then it enters a cycle of 104 steps that repeats for ever and carries it two
cells along each axis per cycle, laying a straight band behind it. The exact onset from the
empty grid is 9,977 steps in the turn trace, or 9,978 if the count starts at the first periodic
step. The cycle contains 58 right turns and 46 left turns, which is why it restores the heading
and leaves 12 new black cells per period. The speed is 2 times root 2 over 104, which is root 2
over 52, cells per step.

Three facts frame everything else.

**The path is always unbounded.** For every initial colouring of the plane, finite or not, the
ant leaves every bounded region. Proved by Bunimovich and Troubetzkoy in 1992. The theorem is
widely called the Cohen-Kong theorem, which is a misattribution that entered the literature
through a 1994 Scientific American column; the proof is Bunimovich and Troubetzkoy's.

**The rule is universal.** A single ant on a finite configuration can evaluate any boolean
circuit, so predicting its behaviour is P-hard (Gajardo, Moreira and Goles, 2002). Universality
and undecidability hold for infinite configurations that are finitely described.

**The highway is conjectured to be unavoidable.** For any configuration with finitely many
black cells, the ant eventually builds the highway. This is open in general. It is proved for
configurations with exactly one black cell, by Hao Ke, in a Lean 4 formalisation that is not yet
peer reviewed.

## 2. Conventions: the detector, the certificate, and the two distances

Every number in this paper depends on three conventions. Version 1 stated them; this version
states them and then measures how much they matter, because the battery showed that two of its
four withdrawn claims were really convention errors.

**The detector.** A highway is a cycle, so the test is on positions: keep the last 728
positions, and every 104 steps compare the most recent 104 with the 104 before them. They must
agree to a constant nonzero drift, and the same drift must hold for six consecutive period
pairs. A pair that repeats with zero drift does not count, and a pair that repeats with a
different drift breaks the run. Onset is reported at the second block of a consistent pair,
which places it about one period after the road physically starts, identically in every run.

The six-pair rule is not decoration. With the single-pair version, 3 runs in 500 fired early on
a coincidence, by 26,416, 297,336 and 426,192 steps.

**The certificate.** After the detector fires, the run continues for 200 further periods and
then the last 21 periods are checked for two things: that the read pattern, meaning the colour
read and the heading at every one of the 104 steps of a period, is identical period on period,
and that the displacement over m periods is exactly m times the one-period drift, for m up to
20. The certificate number is how many consecutive periods both conditions hold for; 20 is a
pass. This is strictly stronger than the detector, which compares positions only. Version 1's
caveat that the detector "does not certify that the periodicity continues for ever" is
narrowed by this measurement but not removed: 20 periods of read-pattern repetition is strong
evidence, not a proof. A proof of permanence would need the induction written out, and the
induction sketched in section 15 is the shape it would take.

**The two distances.** Version 1 reported one number, 22 cells, and described it as the
distance past the edge at which the road forms. There are two such distances and they differ by
14 cells:

- the *maximum-radius distance*, the largest Chebyshev radius from the ant's start reached
  before onset, minus the material's half-width. This is what version 1's 22 measured.
- the *onset-position distance*, the Chebyshev distance from the ant's position at the moment
  the detector fires to the material (to its bounding box, and to its nearest original cell).

The first is larger because the ant reaches its farthest radius several periods before the
detector is willing to declare the road, and travels back inward or sideways in between. Both
are invariant across material size; they are not the same quantity. Section 7 gives both for
every size measured, and this paper uses "the road forms about 24 cells out" for the
maximum-radius measure and "the ant is 10 cells outside the material when the road is declared"
for the other, and never mixes them.

A third convention, the onset convention, is worth one sentence because it moved a number by
more than either distance measure did. An independent reimplementation that declares onset
about ten periods later measures 32 to 34 cells on the maximum-radius measure where version 1's
implementation measures 22. A constant offset cannot move a slope, and it does not move any
invariance claim, but it does move this number. Any comparison of the distance has to fix the
convention first.

## 3. What was already known

The literature check was run before any of this was written, and it is unchanged from version 1
because the battery changed no part of it. A paper that claims a discovery it does not have is
worse than no paper.

**Already published, and this paper does not claim it.**

*The rule and its origin.* Langton (1986), Physica D 22, 120-149. No step count, no period 104,
no word highway in the original.

*The path is unbounded.* Bunimovich and Troubetzkoy (1992), J. Stat. Phys. 67, 289-302. The
name Cohen-Kong attached to this result is a misattribution that comes from Stewart (1994),
Scientific American 271, 104-107.

*The highway conjecture, stated as a conjecture.* Gale, Propp, Sutherland and Troubetzkoy (1995),
Mathematical Intelligencer 17, 48-56, arXiv:math/9501233. They also note that the central
symmetries of the early transient "await a satisfying explanation", which is still true.

*Universality and P-hardness.* Gajardo, Moreira and Goles (2002), Discrete Applied Mathematics
117, 41-50, arXiv:nlin/0306022.

*The set of cells visited infinitely often has no corners.* Troubetzkoy (1997), Alabama Journal
of Mathematics 21.

*The highway's geometry and speed.* Period 104, drift two cells per axis per period, speed root
2 over 52 (Boon 2001, J. Stat. Phys. 102, 355-360). The exact empty-grid onset 9,977 appears in
OEIS A261990 and in Tokarz (2018), arXiv:1807.08789.

*That every finite configuration tested reaches the highway, and that transients run from about
10^3 to 10^5 steps.* Gale et al. (1995) say "about 10,000"; Gajardo, Lutfalla and Rao (2025),
arXiv:2409.10124, write that "the transient phase varies mostly from 1000 to 100,000 iterations"
for small perturbations. Dirgova Luptakova and Pospichal (2015), JAMSI 11, 5-13, optimise
initial conditions specifically to delay the ant as long as possible before it crosses a preset
boundary, which is the same question as a long transient asked the other way round.

*The one-black-cell case is proved.* Hao Ke, "Every One-Black-Cell Langton Ant Reaches the
Period-104 Highway", Lean 4 formalisation with an accompanying artefact, not yet peer reviewed.
The general conjecture remains open.

*Where in the period the ant can board.* Gathellier (2026), Zenodo, doi:10.5281/zenodo.24224324,
proves that only 22 of the 104 phases can be boarding phases, and constructs configurations
realising each of them. This is the sharpest published statement about the moment of entry, and
it is local to the boarding step.

*How long the ant can be confined.* Etse (2026), arXiv:2606.26677, bounds the escaping time from
a finite connected domain as a function of the domain's size: 2^d in general, factorial for
square domains, polynomial in the number of columns for rectangles of fixed height, with exact
maxima for n by n domains at n up to 9 (OEIS A282425). This is prior work on escape time against
size, and it is the nearest published relative of the cage measurement below. The difference
matters: Etse maximises over all configurations inside a fixed domain, which is a worst case,
while the measurement here is the typical growth of the ant's reachable radius in a random
cloud.

*Generalised ants.* Gajardo, Lutfalla and Rao (2025) and Lutfalla (2025, arXiv:2505.05426 and
arXiv:2506.10482) show that related rule strings can have several highways, or highways
alongside other asymptotic behaviour, so the conjecture is specific to the LR ant and does not
generalise. One correction to the framing used during the day: Lutfalla's "Sideways on the
highways" concerns two generalised rule strings, LLRRRL and LLRLRLL, each of which admits both
highway and non-highway behaviour. It is not a result about two ants on one grid.

**Not published, but done, and found only as an unpublished project.** A GitHub repository,
evanmack45/langtons-ant-highway, created 19 September 2026 and described as made by an AI in one
session, reports 41,835,387 simulated configurations, every one of which built the highway. It
includes a full enumeration of every configuration in boxes up to 5 by 5 (33,620,498 runs, all
certified, longest delay 233,232 steps), random boxes from 5 by 5 to 512 by 512 at densities
0.05 to 0.95 (4,730,000 draws, longest 1,323,594 steps), and adversarial searches. Its one
quantitative law for the transient is a fit of median onset against box side k over k = 64 to
512 at density 0.5, giving k^1.14, which it explicitly labels a finite-range fit and not an
asymptotic law. It also reports that 67.4 per cent of random boxes reach the highway sooner than
the empty grid does, and that every wall placed in the highway's path caused a new highway to
form. The repository is not peer reviewed and has no stars or citations; it is nevertheless the
largest body of computation on this question that exists, and it is prior to this work.

**Not published, and not found anywhere.** A popular essay at matpic.com reports 60 random
30 by 30 starting patterns at three densities, onsets from 553 to 42,175 steps with a median of
7,162, and notes that the density of the starting square makes little difference.

**What the check did not find.** No published measurement of how far past the edge of the
initial material the highway forms, and no statement that the road is always built outside the
material rather than inside it. No statement that the clear plane around the material has to be
a certain width before a highway can form at all. No measurement of the growth of the ant's
reachable radius, of the waiting time at each ring, or of a power law linking the two. No
decomposition of the onset into an escape term and a lag term. No bound on the highway from an
infinite configuration. Those are the things this paper reports as new, and section 14 states
how far each one can be pushed.

## 4. Methods

**Constructions.** A *cloud* is a square of half-width k, every cell in [-k,k] squared black
independently with probability equal to the density, the ant starting at the centre. Its mean
black-cell count is (2k+1)^2 times the density, so k = 512 to 4096 at density 0.5 gives 525,312
to 33,562,624 black cells. A *solid block* is every cell of such a square black. A *corridor* is
a cloud of half-width k on a torus of side 2k+2m, so the material has m cells of clear plane on
each side before the wrap. The *infinite cloud* is the hash construction of section 10. Seeds
are derived from (k, run index) so that any single run is reproducible on its own; every seed
used in this paper is in the accompanying files.

**Simulator.** C99, gcc -O2, one file, about 230 lines. A bit grid over the plane, unbounded in
the sense of a large allocated plane with a 4,096-cell margin on every side; no walls, no torus
unless asked. About 15 million ant steps per second on one core, cloud generation included. It
was validated against version 1's own numbers before anything else ran: blank grid 10,088, solid
block of side 600 10,088, solid disc of radius 50 10,088, all three matching version 1 exactly.

**Statistics.** Onsets are compared through medians, with 95 per cent bootstrap intervals from
4,000 resamples of the median. Slopes are ordinary least squares on log onset against log cells,
with the standard error of the slope and r squared reported; a slope quoted without an interval
is a point estimate from a single fit and is labelled as such. Proportions in the corridor
experiment carry Wilson intervals, and the corridor's 50 per cent point comes from a logistic
fit by binomial deviance with a bootstrap interval from 300 binomial redraws. Every claim about
a distribution's shape is made from at least 40 runs at that condition and usually 60 to 120,
because the earlier phase of this work showed what 8 to 24 runs do to a heavy-tailed median.

**The cage.** Track the ant's Chebyshev radius from its start after every step. A *record event*
is a step at which the radius exceeds every previous value; the increment is the size of the
excess and the *dwell* is the number of steps since the previous record event. The time to reach
radius R is the step of the record event at radius R, and the exponent is the slope of log time
against log R. Radii below 2 are excluded from fits because the first few records happen inside
the first few dozen steps.

**What ran and what did not.** All 820 size-study runs, all 1,400 corridor and control runs and all 820
certificates ran on this machine in about six minutes of one core. The battery's 1,850 runs and
version 1's 10,000-run distribution are reused and are identified as such wherever they appear;
nothing in either was re-weighted or re-fitted. The largest single run here is 62,023,936 steps
at k = 4096, a sixth of its cap, so no number in this paper is a censoring bound. Nothing was
censored: 0 of 820 runs in the size study and 0 of 1,260 in the corridor sweep hit a cap except
where a corridor is reported as never firing, which is the measurement.

**Exact versus heuristic.** Numbers from the simulator are exact integer counts. Numbers marked
"heuristic" in what follows are fits, extrapolations, or model-based quantities; the three that
matter are the additive form's coefficients (section 9), the logistic 50 per cent point in the
corridor (section 6), and the claim that the exponent curve's flat segment is 2.0 rather than
1.95 (section 8), where the standard error is 0.001 to 0.004 and the disagreement between sizes
is larger than that.

## 5. The onset distribution, and the size law

**The baseline.** 10,000 independent runs, each a 50 per cent cloud with k drawn uniformly from
8 to 32, the ant at the centre, step cap 20,000,000. Every run reached the highway. Nothing was
censored. This distribution is reused from the first phase of the programme and is unchanged by
the battery, so it is not rerun here.

| statistic | value |
|---|---|
| runs | 10,000 |
| reached the highway | 10,000 |
| minimum | 416 |
| first quartile | 4,576 |
| median | 9,464 |
| mean | 13,486 |
| third quartile | 17,992 |
| 90th percentile | 29,546 |
| 99th percentile | 63,025 |
| maximum | 155,376 |
| above 10^5 | 9 (0.09 per cent) |
| above 10^6 | 0 |

The distribution is wide and right skewed: the 99th percentile is 6.7 times the median, and the
spread does not narrow with size. Any conclusion drawn from one run per condition is worthless
in this regime, which is the single most useful methodological fact of the day. Section 13 shows
the trap catching this paper's own battery, in the same afternoon, one level up.

**The size study, rerun.** 820 runs, 100 at each of seven half-widths and 120 at k = 4096. Every
number below is new. Version 1's study stopped at k = 2048 and its medians agree with these to
within sampling noise at every size it covered (288,028 against 274,300 at k = 384; 376,012
against 422,396 at k = 512; 736,268 against 708,968 at k = 768; 1,195,012 against 1,227,304 at
k = 1024; 3,972,072 against 4,092,764 at k = 2048).

| k | black cells | runs | min | q1 | median | q3 | p99 | max | median 95 per cent CI |
|---|---|---|---|---|---|---|---|---|---|
| 128 | 33,024 | 100 | 4,264 | 29,744 | 63,284 | 106,704 | 316,264 | 403,728 | 52,416 to 86,216 |
| 256 | 131,584 | 100 | 16,224 | 101,816 | 179,036 | 261,456 | 709,696 | 817,128 | 150,904 to 204,776 |
| 384 | 295,680 | 100 | 56,368 | 144,664 | 274,300 | 433,160 | 1,140,672 | 1,261,728 | 231,816 to 320,372 |
| 512 | 525,312 | 100 | 47,112 | 275,288 | 422,396 | 746,928 | 2,242,136 | 3,427,008 | 343,200 to 472,264 |
| 768 | 1,181,184 | 100 | 115,960 | 435,032 | 708,968 | 1,026,480 | 2,961,816 | 4,259,424 | 611,208 to 819,936 |
| 1024 | 2,099,200 | 100 | 231,400 | 801,216 | 1,227,304 | 1,996,696 | 4,365,608 | 5,189,496 | 1,085,240 to 1,467,336 |
| 2048 | 8,392,704 | 100 | 892,112 | 2,711,072 | 4,092,764 | 6,278,376 | 19,891,976 | 20,504,120 | 3,531,944 to 4,938,180 |
| 4096 | 33,562,624 | 120 | 3,320,928 | 7,582,224 | 12,121,512 | 18,941,520 | 50,234,392 | 62,023,936 | 9,416,212 to 14,353,352 |

The largest onset in the study is 62,023,936 steps at k = 4096, a sixth of its 400,000,000 cap.
Nothing is censored.

**The slopes.**

| step | local slope | onset / black cells at the upper size |
|---|---|---|
| 128 to 256 | +0.752 | 1.361 |
| 256 to 384 | +0.527 | 0.928 |
| 384 to 512 | +0.751 | 0.804 |
| 512 to 768 | +0.639 | 0.600 |
| 768 to 1024 | +0.954 | 0.585 |
| 1024 to 2048 | +0.869 | 0.488 |
| 2048 to 4096 | +0.783 | 0.361 |

Pooled over all 820 runs: onset = 15.8 times cells^0.778, slope 0.778 with standard error 0.012,
r squared 0.839. Restricted to k = 128 to 1024 the slope is 0.719 (se 0.022); restricted to
k = 512 to 4096 it is 0.820 (se 0.020); restricted to k = 1024 to 4096 it is 0.827 (se 0.031).

Two things are worth reading off that table and neither is a law. First, the onset-to-cells
ratio falls monotonically across the whole range, from 1.92 at k = 128 to 0.36 at k = 4096, by a
factor of 5.3. Version 1's falsifier for its own additive model was "an onset-to-cells ratio that
stops falling", and it has not stopped falling: over the last three sizes it goes 0.488, 0.361,
which is a fall of 26 per cent while the size doubles twice. Second, the local slope does not
settle. It wanders between 0.53 and 0.95 with intervals that overlap, exactly as version 1 found
over its narrower range, and the reason is now measurable rather than assumed: the onset is a
diffusive term plus a lag, and a lag that grows from 53,000 to 324,000 across this range moves
the local slope around without any change of mechanism. Section 9 gives the decomposition and
the fit.

Version 1 warned that 0.80 might climb to 1.0 or settle at 0.85. On four times the area range it
does neither: the pooled value is 0.778 over everything, 0.827 over the largest three sizes, and
the ratio keeps falling because the lag keeps growing. This is what an additive form looks like
when the additive constant is itself growing slowly, and it is the last word this data has on
the question.

## 6. The clearance threshold

This is the result that should have led version 1, and it did not exist when version 1 was
written. It came out of the battery as an extension and it is the strongest thing in either
version.

**The question.** The road forms about 24 cells outside the material. Is that a description of
where it happens to end up, or is it a requirement? Put the material in a corridor and narrow
the corridor. If the distance is a requirement, there is a width below which no highway forms at
all, and the width should be set by the road's geometry.

**The setup.** A 50 per cent cloud of half-width 32 on a torus of side 64+2m, so the material has
m cells of clear plane on each side before the wrap. m from 4 to 32, 60 seeds at each m, cap
2,000,000 steps. Same seeds at every m, so the comparison is paired in the material. Control:
the same cloud on the open plane, 60 seeds, median onset 12,740.

**The result.**

| m | highways formed | fraction | 95 per cent Wilson | median onset of those that formed | ratio to open plane |
|---|---|---|---|---|---|
| 4 | 0 of 60 | 0.000 | 0.00 to 0.06 | none | |
| 8 | 0 of 60 | 0.000 | 0.00 to 0.06 | none | |
| 10 | 0 of 60 | 0.000 | 0.00 to 0.06 | none | |
| 12 | 0 of 60 | 0.000 | 0.00 to 0.06 | none | |
| 14 | 3 of 60 | 0.050 | 0.02 to 0.14 | 22,256 | 1.747 |
| 16 | 9 of 60 | 0.150 | 0.08 to 0.26 | 16,744 | 1.314 |
| 18 | 17 of 60 | 0.283 | 0.19 to 0.41 | 11,648 | 0.914 |
| 20 | 35 of 60 | 0.583 | 0.46 to 0.70 | 12,584 | 0.988 |
| 22 | 52 of 60 | 0.867 | 0.76 to 0.93 | 12,480 | 0.980 |
| 24 | 55 of 60 | 0.917 | 0.82 to 0.96 | 12,792 | 1.004 |
| 26 | 60 of 60 | 1.000 | 0.94 to 1.00 | 13,208 | 1.037 |
| 28 | 60 of 60 | 1.000 | 0.94 to 1.00 | 13,052 | 1.024 |
| 32 | 60 of 60 | 1.000 | 0.94 to 1.00 | 13,156 | 1.033 |

A logistic fit on binomial deviance puts the 50 per cent point at **m = 19.3 cells**, with a
bootstrap 95 per cent interval of 18.8 to 19.7 and a fitted width of 1.60 cells. Below 13 cells
of clear plane the highway does not form in 240 runs. Above 26 it forms in every run, at the
open-plane time. The transition is 13 cells wide in total and centred on 19.3.

**The threshold is a property of the road, not of the cloud.** The same sweep at three material
sizes:

| k | logistic 50 per cent point | fitted width | runs per corridor | open-plane median onset |
|---|---|---|---|---|
| 8 | 22.5 cells | 2.40 | 40 | 4,888 |
| 32 | 19.4 cells | 1.70 | 60 | 12,740 |
| 128 | 18.2 cells | 1.10 | 40 | 66,820 |

At k = 8 the material is smaller than the clearance it needs, and the requirement is 22.5
cells; at k = 128 the material is sixteen times the clearance and the requirement has settled at
18.2. So the clearance is not a fixed constant either, but it varies by 4.3 cells over a
sixteenfold range in material size, against a factor of 16 in the size itself. It is a property
of the road's footprint, weakly modulated by the material's scale.

**Why 19 cells, and what it means.** The mechanism is visible in the geometry. The highway is a
band about 10 cells wide. During one period the ant's read footprint extends about 10 cells
behind and ahead of its per-period displacement of two cells per axis, so the cycle the detector
is looking for needs a strip about 10 cells wide to sit in, and the ant needs room to establish
it, which takes about six periods, and six periods of travel is 17 cells along the diagonal. Ten
plus a few is 19. The number is not a coincidence of the torus: the torus is only the instrument
that sets the boundary.

That converts the exit distance from a statistic into a constraint. A cloud with less than about
19 cells of clear plane around it cannot build a road there, and section 10 shows what happens
instead: an infinite configuration has no clear plane at all, and no highway formed in 8 billion
steps.

**One caveat, stated plainly.** The corridor is periodic, and a torus of side 64+2m is not the
open plane. What the experiment measures is that a wall at distance m prevents the highway; it
does not measure that the wall is the only thing preventing it. The control at m = 32, which has
32 cells of clearance and reproduces the open-plane onset to within 3 per cent, is the evidence
that the torus itself is doing no work at large m. The battery's separate loose-torus test, a
torus of side 2k+64 against the open plane at k = 32, gives 40 of 40 firing at 15,808 against
15,704, a ratio of 1.007, which says the same thing independently.

## 7. Where the road forms: two measures, not one

**Not one run in 820 built its highway inside its material.** In every run of the size study the
ant left the starting cloud before the road was declared, and the onset position was outside the
material's bounding box in 820 of 820. Version 1's count was 500 of 500 over 144 to 8,392,590
black cells; the count here is 820 of 820 over 33,024 to 33,562,624 black cells, a factor of
1,016 in material, which is a factor of a thousand in area.

**The two measures.** Both computed on the same 820 runs:

| k | maximum-radius distance, median (IQR) | onset position to bounding box, median (IQR) | onset position to nearest original cell, median (IQR) |
|---|---|---|---|
| 128 | 25 (22 to 28) | 10 (8 to 14) | 10 (8 to 14) |
| 256 | 24 (22 to 28) | 10 (8 to 14) | 10 (8 to 14) |
| 384 | 25 (22 to 29) | 10 (8 to 14) | 10 (8 to 14) |
| 512 | 25 (22 to 29) | 10 (8 to 14) | 10 (8 to 14) |
| 768 | 24.5 (22 to 28) | 10 (8 to 14) | 10 (8 to 14) |
| 1024 | 26 (22 to 29) | 11 (8 to 14) | 11 (8 to 14) |
| 2048 | 24 (22 to 27) | 10 (8 to 14) | 10 (8 to 14) |
| 4096 | 24 (22 to 27) | 10 (8 to 12) | not measured |

The maximum-radius measure has a spread of 2 cells in its median across a thousandfold range in
material. The onset-position measure has a spread of 1 cell. The gap between them is 14 to 15
cells at every size, and it is the distance the road travels between the moment it physically
starts and the moment the six-pair detector is willing to declare it.

At k = 4096 the nearest-original-cell distance was not measured, because the run would have had
to hold 67 million material coordinates in memory alongside the grid. The bounding-box measure,
which needs no list, was measured at every size.

**Shape families.** 180 runs across six shapes, 30 each, from the battery and unchanged here
because nothing in the new framing changes what they measure: a disc of radius 40, an annulus of
radius 40 and thickness 5 with the ant starting on the ring, a triangle of side 120, two discs of
radius 20 separated by 200 cells, a graded cloud of half-width 60 with density falling from 0.5
at the centre to 0.1 at the edge, and a square cloud of half-width 60 as the control.

| shape | runs | median onset | onset position to box | onset position to nearest cell | roads built on material |
|---|---|---|---|---|---|
| disc | 30 | 13,260 | 5 | 9 (3 to 27) | 0 |
| graded | 30 | 26,364 | 10 | 10 (3 to 30) | 0 |
| annulus | 30 | 2,652 | 1 | 9 (5 to 19) | 0 |
| square | 30 | 31,564 | 10 | 10 (4 to 20) | 0 |
| triangle | 30 | 17,212 | 4 | 10 (1 to 19) | 0 |
| two blobs | 30 | 8,216 | 11 | 10.5 (4 to 23) | 0 |

The bounding-box measure is not invariant across shapes, with medians from 1 to 11, and that is
the same lesson as section 7's first table: for a concave or multi-piece shape the box is much
larger than the material, so the ant can be well outside the material and inside the box. The
nearest-cell distance is the invariant one, at 9 to 10.5 across all six families, a spread of 1.5
cells on a quantity whose per-run range is 1 to 30.

One shape deserves its own sentence. In the annulus the ant starts on the ring, falls into the
35-cell hole and builds its road inside the cavity, 9 cells from the nearest material, at a
median of 2,652 steps, a quarter of the blank-plane onset. The invariant is about distance to
material, not about being outside an enclosure. A ring of material 5 cells thick and 40 cells in
radius does not trap the ant for a moment.

**An unbounded wall.** A stripe of half-width W with W = 10, 50, 200, 50 per cent density and
unbounded along the band to 8,000 cells each way; and a half-plane of material at x at least 0,
2,000 deep and 8,000 each way in y, with the ant starting on the boundary. 20 seeds each, cap
20,000,000 steps, from the battery.

| material | median onset | distance to edge | certificate |
|---|---|---|---|
| stripe W = 10 | 14,456 | 9 | 20 of 20 |
| stripe W = 50 | 32,864 | 10 | 20 of 20 |
| stripe W = 200 | 227,084 | 10 | 20 of 20 |
| half-plane | 929,136 | 10 | 20 of 20 |

Every run fires, every certificate passes, and the distance past the edge is 9 to 10 cells for
every width and for the unbounded wall, with no trend in W. The onset is not invariant and the
half-plane is the extreme case: with material on one side extending for ever, the ant leaves it
within 5 steps of the start and then takes a median of 929,136 steps to build its road, ninety
times the blank-plane onset. Distance invariant, time not. This is the cleanest separation of
the two quantities that this programme has.

## 8. The cage: an exponent that belongs to the cloud, and a dwell that does not scale

The question this section answers: how does the ant get out? It is not a random walk and it is
not a drift. Version 1 answered with three claims. One survives in changed form, one is
withdrawn, and one was never a measurement.

**The radius grows by exactly one cell at a time, and that is a theorem, not a result.** Version
1 reported 495 record events in 12 runs, every increment +1, as the first half of the cage
result. It is a consequence of the metric: the Chebyshev radius is a maximum of |x| and |y|, each
of which changes by at most one per step, so no nearest-neighbour process can produce an
increment larger than 1. Measured on four process families, 10 runs each:

| process | runs | record events | largest increment |
|---|---|---|---|
| pure random walk, no rule, no grid, no material | 10 | 16,440 | 1 |
| deterministic expanding square spiral | 10 | 2,240 | 1 |
| Langton RL, blank grid | 10 | 310 | 1 |
| Langton RL, 50 per cent cloud at k = 32 | 10 | 609 | 1 |

19,599 record events, every one an increment of exactly 1, of which 18,680 came from processes
that are not Langton's ant at all. This paper reports it once, here, as a remark about the
metric, and puts no weight on it. Any future paper that presents it as a discovery will be
caught by the random walk.

**The exponent is a function of the material's size.** This is the correction that matters. The
time to push the cage out to radius R, fitted as the slope of log t against log R over every
record event with R at least 2:

| k | runs | largest R reached | pooled exponent | se | per-run median | per-run range |
|---|---|---|---|---|---|---|
| 8 | 60 | 61 | 2.996 | 0.018 | 3.018 | 2.20 to 3.59 |
| 16 | 60 | 75 | 2.940 | 0.020 | 2.933 | 2.04 to 3.77 |
| 24 | 60 | 68 | 2.795 | 0.020 | 2.776 | 1.80 to 3.49 |
| 32 | 60 | 79 | 2.758 | 0.018 | 2.727 | 1.48 to 3.34 |
| 48 | 60 | 93 | 2.423 | 0.016 | 2.404 | 1.61 to 3.05 |
| 64 | 60 | 112 | 2.309 | 0.013 | 2.266 | 1.70 to 3.00 |
| 128 | 100 | 188 | 2.082 | 0.007 | 2.073 | 1.45 to 2.62 |
| 256 | 100 | 299 | 2.053 | 0.004 | 2.039 | 1.48 to 2.56 |
| 384 | 100 | 425 | 1.981 | 0.003 | 1.986 | 1.43 to 2.57 |
| 512 | 100 | 566 | 2.023 | 0.003 | 1.992 | 1.33 to 2.62 |
| 768 | 100 | 824 | 1.972 | 0.002 | 1.964 | 1.45 to 2.52 |
| 1024 | 100 | 1082 | 1.989 | 0.002 | 1.984 | 1.42 to 2.50 |
| 2048 | 100 | 2106 | 2.005 | 0.001 | 2.009 | 1.27 to 2.56 |
| 4096 | 120 | 4144 | 1.959 | 0.001 | 1.944 | 1.44 to 2.52 |

The curve falls from 3.0 to 2.0 and then stops falling. Every size from 128 to 4096 sits between
1.959 and 2.082, and the disagreement between those sizes is larger than their standard errors,
so the flat segment is 2.0 to within about 0.05 rather than to three decimals. Version 1's 2.27
came from clouds of half-width 32, 64 and 96, which sit at 2.758, 2.309 and about 2.3 on this
curve. It was one point on a falling curve, and version 1's invariance test, three densities and
three solid discs all at fixed k = 48, held the exponent constant because it held the material
size constant, which is the wrong variable.

**There is no steepening inside a run either.** Version 1's three candidate explanations for its
2.27 against 0.80 gap included the possibility that the exponent grows with radius. It does not.
Local slopes of log t against log R in windows, pooled over the 220 runs at k = 2048 and 4096:

| window | slope | se | points |
|---|---|---|---|
| R in [5, 20) | 1.910 | 0.025 | 3,300 |
| R in [20, 60) | 1.931 | 0.022 | 8,800 |
| R in [60, 150) | 2.026 | 0.018 | 19,800 |
| R in [150, 400) | 2.012 | 0.011 | 55,000 |
| R in [400, 1200) | 1.979 | 0.005 | 176,000 |
| R in [1200, 4000) | 1.906 | 0.003 | 423,519 |

Flat at 2.0 from radius 5 to radius 4,000, over nearly three decades. So the exponent at the
radii the escape actually uses is 2.0, which predicts an onset growing as cells^1.0, and the gap
version 1 flags in its section 11 as unexplained closes. What remains below 1.0 is the lag, and
section 9 fits it.

The mechanism, offered as a hypothesis and not measured: for clouds smaller than the clearance of
section 6, the last few rings before onset dominate the fit, and those rings are expensive
because the cage is being pushed through the material's edge, where it has to break out of a
compact object. For clouds larger than the clearance, the fit is dominated by interior rings
where the cost is diffusive. The crossover at k of about 64 to 128 is where the material becomes
several times the road's own footprint, and it is the same scale at which the corridor threshold
settles at k = 128.

**The dwell does not scale, and "each ring costs more than the last" is withdrawn.** Version 1
reported median waits rising from 2 steps at radius 10 to 86 at radius 35 and a mean of 1,489 at
radius 41. Measured over 457,419 dwells at radii from 1,100 to 4,100 and 125,400 from 530 to
1,100, the bulk of the per-ring cost does not move at all:

| band | dwells | median | mean | p90 | maximum | Hill index |
|---|---|---|---|---|---|---|
| 10 to 30 | 4,400 | 2 | 33.5 | 66 | 2,302 | 0.97 |
| 30 to 60 | 6,600 | 6 | 79.1 | 82 | 12,834 | 0.68 |
| 60 to 120 | 13,200 | 2 | 155.9 | 86 | 56,647 | 0.58 |
| 120 to 250 | 28,600 | 2 | 307.4 | 86 | 173,063 | 0.53 |
| 250 to 530 | 61,600 | 6 | 630.5 | 86 | 700,362 | 0.51 |
| 530 to 1,100 | 125,400 | 6 | 1,254.7 | 86 | 2,531,571 | 0.50 |
| 1,100 to 4,100 | 457,419 | 6 | 4,048.3 | 90 | 40,918,642 | 0.49 |

The median alternates between 2 and 6 steps and has no trend in radius. The 90th percentile is
86 in six of the seven bands. The fraction of waits of 6 steps or fewer is between 0.54 and 0.63
at every radius tested, from 10 to 3,000. The mean rises by a factor of 121 across the range and
the Hill index falls from 0.97 to 0.49; below 1 the mean of the distribution is not defined, so
the mean is not an estimate of anything stable and the growth of the transient is entirely in
the tail. The largest single wait at radius above 1,100 is 40,918,642 steps against a median of
6.

Version 1's table was built from one sample per ring per run with 12 runs, so its "median 86 at
radius 35" is one run's value and its "mean 1,489 at radius 41" is the largest few waits in a
sample of twelve divided by twelve. Version 1's own methodological lesson about single runs of a
heavy-tailed distribution applies to the mean, one level up, and it did not apply it.

One methodological admission about the battery's version of this test, which this paper keeps
and does not lean on. The battery tested for collapse by rescaling each band's dwells by its own
median and computing the Kolmogorov distance between adjacent bands; it got 0.48 to 0.57, which
is a large distance and was read as no collapse. That reading is right in substance but the test
is weak on lattice-valued data, because dividing a distribution concentrated on 2 and 6 by 2 or
by 6 puts the two on different lattices and inflates the distance whatever the shape. The
statements that carry the result are the flat median, the flat 90th percentile, the flat
fraction of small waits, and the falling Hill index, none of which depends on the rescaling.

**What the cage really is, on this evidence.** A sum of per-ring costs whose bulk is constant at
a few steps and whose tail has index about 0.5 to 1.0. The R-squared growth of t against R is
then a statement about a sum dominated by rare large waits, not about a deterministic per-ring
cost. That is a more interesting object than version 1 described, and it is the one that would
connect to the theory of subordinated processes.

## 9. The model: a diffusive escape plus a lag

The model in one sentence: the ant wanders out of its material in a time proportional to the
material's area, then spends a further lag, of the same order at every size above a few
hundred, before a road forms in the clear plane the material has left around it.

**The escape is diffusive.** Median first exit from the material's bounding box, from the size
study:

| k | median first exit | first exit / k^2 | median lag | lag 95 per cent interval |
|---|---|---|---|---|
| 128 | 12,035 | 0.735 | 53,412 | 36,807 to 74,918 |
| 256 | 50,246 | 0.767 | 106,690 | 85,004 to 132,114 |
| 384 | 100,421 | 0.681 | 140,769 | 102,803 to 168,387 |
| 512 | 197,169 | 0.752 | 189,472 | 146,648 to 282,779 |
| 768 | 394,273 | 0.668 | 174,028 | 97,119 to 305,970 |
| 1024 | 679,973 | 0.648 | 255,615 | 207,984 to 474,182 |
| 2048 | 2,814,531 | 0.671 | 259,504 | 187,747 to 1,044,479 |
| 4096 | 9,349,873 | 0.557 | 323,570 | 130,309 to 590,110 |

Median first exit against k has slope 1.924 with standard error 0.020 and r squared 0.999 over
these eight sizes. First exit divided by k squared sits between 0.56 and 0.77 with no trend. The
battery's separate 240-run sweep over k = 32 to 1024 gives a slope of 1.974 (se 0.060) and a
pooled slope over all runs of 2.002 (se 0.037). The escape is diffusive across seven doublings
of the material's size, and this is the load-bearing half of the model.

**The lag grows slowly and is badly measured.** The lag, the difference between onset and first
exit, rises from 53,000 at k = 128 to 324,000 at k = 4096, a factor of 6 while the escape time
grows by a factor of 777. Its bootstrap intervals are wide and widen with k: at k = 2048 the
interval spans a factor of 5.6. The battery's independent sample at k = 4096, 90 runs, gave a
lag median of 415,910 with an interval from 152,000 to 639,000, and at k = 8192, 30 runs,
325,197. Neither saturation nor continued growth is established at these sample sizes, and this
paper does not claim either.

**The additive form.** Fitting onset = a k^2 + L to the five medians at k = 512 to 4096 gives
a = 0.7011 and L = 507,432 with r squared 0.9943:

| k | median onset | a k^2 + L | ratio |
|---|---|---|---|
| 512 | 422,396 | 691,222 | 0.611 |
| 768 | 708,968 | 920,961 | 0.770 |
| 1024 | 1,227,304 | 1,242,596 | 0.988 |
| 2048 | 4,092,764 | 3,448,091 | 1.187 |
| 4096 | 12,121,512 | 12,270,071 | 0.988 |

Fitted on the last three points only, k = 1024 to 4096, a = 0.6770 and L = 844,333, r squared
0.9956, and the residuals are within 3 per cent at all three. Extrapolated four times beyond the
largest size fitted, to the battery's 30 runs at k = 8192 whose median onset is 45,048,016, the
five-point fit predicts 47,557,989, a ratio of 0.947, and the three-point fit predicts
46,280,011, a ratio of 0.973. The form fails at the small end, 0.41 and 0.61 at k = 512, exactly
as version 1 said it would below k of about 384.

So the additive decomposition is a good description over k = 512 to 8192, a factor of 16 in k
where version 1 fitted five sizes spanning a factor of 5.3, and it is still not a law. Its fitted lag, 507,000 to 844,000,
is larger than version 1's 180,370 by a factor of three, which is what happens when a fit is
asked to reach twice as far: the lag absorbs the fact that the ratio to cells keeps falling.

**What it explains, and what it does not.**

It explains the shape of the onset curve and the wandering local slope. A diffusive term under a
slowly growing additive constant bends a log-log slope below 1 at the small end and lets it
climb, and a constant that is itself growing keeps the climb from arriving.

It now also explains the exponent, which version 1 could not. The cage exponent at the radii the
escape uses is 2.0 (section 8), so the escape term is R squared evaluated at R of order k, which
is the same k squared the fit finds. Version 1 treated its 2.27 against 0.80 as a gap with three
candidate explanations and no way to choose. There is no gap: the exponent measured over two
decades was a small-cloud artefact, and over three it is 2.0.

It does not explain the lag. Nothing here says why the wait between leaving the material and
building the road is 53,000 steps at k = 128 and 324,000 at k = 4096, why it has the spread it
has, or whether it saturates. That is the largest single hole in the account, and section 6 is
the only handle on it: the lag is the time to establish a cycle that needs a strip about 19 cells
wide, and a wider material leaves a longer path for the ant to wander before it settles into one.

**The certificate, and the one run it caught.** 819 of 820 size-study runs pass the 20-period
read-pattern certificate. The failure is at k = 4096, seed 7058: the detector fires at 9,450,272
with a maximum-radius distance of 24 cells, in the same range as every other run, and then the
read pattern does not repeat once in the 200 periods that follow. Rerun with a longer window, a
cycle is present again 2,000 periods after detection, so the run does have a highway and the
detector declared it early on a six-period positional coincidence. This is the first detector
false positive found anywhere in the programme that the certificate caught, and it is why the
certificate is not decoration: version 1's six-pair rule is not sufficient at k = 4096, at a rate
of about 1 in 120 runs at that size. Excluding the run moves the k = 4096 median from 12,121,512
to 12,269,088, which is inside the bootstrap interval either way.

The battery's own 90-run certificate sample, at k = 128 to 2048, passes 90 of 90, and the
certificate correctly fails on a solid block of side 600, where the road built inside the block
reaches the block's edge 14,500 steps after onset and is destroyed. A certificate that passes
everything would be worthless; this one has now failed on the one case where the cycle really
does break and on the one case where the detector fired early.

## 10. What does not work: the negatives, and the infinite cloud

A programme that only reports what worked is not a report. These routes were tried and each came
back empty. They are unchanged from version 1 except where noted, because the battery re-tested
two of them and both held.

**No bounded active core.** Define the active-core depth A as the largest distance behind the
ant's travel frontier from which the future still reads a cell, measured along the actual drift
direction, horizon free. A is finite and converges for every configuration measured, so the
per-state version of the lemma is true. It is also implied by the conjecture, which makes it
useless as a step toward the conjecture. The version with content is a bound that does not depend
on the state, and that is false twice over:

- A grows as onset^0.541, standard error 0.014, r squared 0.897, over 180 configurations with k
  from 4 to 128 and onsets from 229 to 277,566. A separate 40-configuration run gave 0.525 with
  standard error 0.023.
- At matched onset near 20,000, small configurations (k at most 8) give A median 68 and large
  ones (k at least 64) give median 148. Two configurations with the same transient length differ
  by a factor of 2.2 because their starting objects differ in size.
- For large k, A is capped by the starting object's own extent along the drift axis: at k = 128
  the median ratio is 0.64, and A is at or below the extent in 55 of 60 configurations with k at
  least 64.
- Subtracting the extent does not leave a bounded remainder. At k = 5, where the extent is a fixed
  7 cells, the residual grows as onset^0.543, r squared 0.881.

What is bounded is the fixed-lookahead version: truncating every cell further than R from the ant
and asking whether the next K steps change gives a window of 7 cells median and 48 worst, and
that window does not grow as K goes from 500 to 50,000. So the dependency window is bounded for
any practical lookahead and unbounded over the actual future. The lemma needed the second.

**No fixed lookahead bound.** The influence radius, defined as the largest distance from the ant
to a black cell visited within the next K steps, is 5 to 7 at onset and flat in K, because the
highway is a band about 10 cells wide. During the transient it is 42 and flat for k = 64, but 366
and still growing for k = 768. It scales with the object.

**No small gateway set.** Distinct entry states at neighbourhood radius 2: 85 over 200 onsets,
and 89 at radius 3. The count grows with the sample, so there is no small enumerable set of
states through which the ant must pass.

**No usable precursor, and now a sharper version of it.** Version 1 tested the local 3 by 3 state
around the ant plus its heading. The 3 by 3 state had already appeared in the previous 600 steps
for 32 per cent of steps on a plateau far from onset, and that fraction climbs before the road:
0.333 at 832 steps before onset, 0.347 at 624, 0.390 at 416, 0.451 at 312. The rise begins at the
same distance in every onset bin, from transients under 4,000 to transients over 32,000, which is
the signature of a precursor at a fixed distance rather than of the highway arriving early. But
the amplitude halves for long transients, and the run-to-run standard deviation of the same
statistic is 0.074, which is 2.5 times the whole effect. Tested as a live alarm, every threshold
that catches the rise also fires a median 3,600 to 4,400 steps early in about 90 per cent of
runs. The precursor is real as a population average and useless as a signal on one run.

The battery extended this to the cage, which version 1 had not tested, and this paper reran it on
820 runs with a fairer control. Nine features per run, all available before onset: the time to
reach radius 5, 10, 15, 20, 25 and 30, the mean dwell for radius at most 20, the first-exit time,
and an intercept. Ordinary least squares on log onset, trained and tested on disjoint sizes.

| features | held-out Spearman | median error | constant baseline | within a factor of 2 |
|---|---|---|---|---|
| cage prefix, no first exit, sizes extrapolated | 0.068 | 25.25 | 2.29 | 0 per cent |
| cage prefix, no first exit, sizes interpolated | 0.074 | 7.10 | 2.44 | 16 per cent |
| cage prefix with first exit, sizes extrapolated | 0.918 | 1.819 | 2.29 | 57 per cent |
| cage prefix with first exit, sizes interpolated | 0.881 | 1.412 | 2.44 | 83 per cent |
| the size law alone, a k^2 + L, no per-run data | 0.849 | 1.738 | 2.29 | 60 per cent |

The first two rows are the answer to the question as version 1 posed it, and it is no: the cage
prefix carries no information about the onset. The third and fourth rows look like a success and
are not one. Adding the first-exit time makes the prediction good, and the size law alone, which
uses no per-run data at all and only knows how big the material was, does as well or better on
the same runs. So the apparent skill is the model inferring the material's size from how long the
ant took to leave it, and the size law then doing all the work. There is no precursor; there is a
size estimator.

The battery's own version of this test, trained on k = 8, 16, 32 and 64 and tested on 24 and 48,
reproduces exactly on these files: held-out Spearman 0.204 against a constant baseline error of
1.776, in-sample 0.555. That reproduction is the check that this paper's reimplementation of the
battery's analysis is faithful.

**Three further routes that failed.** *Round structure.* Cutting the transient at reversals of
the along-track coordinate gives 4,989 segments with median length 2 and mean 2.00, which is
noise. Cutting at returns to territory last visited more than 50, 200 or 1,000 steps ago gives
3,321, 2,466 and 1,344 rounds, and the round lengths show no scale structure. *Targeted search.*
Hill climbing on onset with 1 to 3 cell mutations and random restarts, 3,400 evaluations in 5 by
5 boxes, found a best onset of 53,770. Random sampling at 3,000 draws reached 131,699. There is
no local gradient in onset. *Tail extrapolation.* A power law fitted to the top 30 per cent of the
onset distribution gives a stable index of 0.158 to 0.198 across five box sizes, but that index,
extrapolated, predicts about 12 per cent of onsets above a million steps, while an exhaustive
enumeration of 33.6 million configurations up to 5 by 5 found a maximum of 233,232. The fitted
law describes the body, not the tail.

**The infinite cloud: a bound, not a proof.** A configuration with no edge cannot be stored, so
blackness was decided by hashing coordinates and only the ant's footprint was kept. Five runs,
three densities, eight billion ant steps in total.

| density | seed | steps | onset | cells flipped | max distance from start |
|---|---|---|---|---|---|
| 0.50 | 12345 | 4,000,000,000 | none | 412,314,586 | 83,656 |
| 0.25 | 777 | 1,000,000,000 | none | 75,788,034 | 44,793 |
| 0.75 | 999 | 1,000,000,000 | none | 70,527,316 | 26,678 |
| 0.50 | 424242 | 1,000,000,000 | none | 102,312,496 | 35,632 |
| 0.50 | 8675309 | 1,000,000,000 | none | 96,064,062 | 26,481 |

The detector never fired. Read this as a hard bound and not as a theorem: the correct statement
is "no highway within four billion steps at density 0.5", not "never". Section 6 makes it a
sharper statement than version 1 could make. A road needs about 19 cells of clear plane and an
infinite cloud has none, so the infinite case is not a counterexample to anything; it is the
limit of the same rule, and the limit is the one place the road cannot be built.

## 11. Invariances, and the independent replication

**Black material and white material are the same.** A black disc of radius R on a white plane and
a white disc of the same radius punched into an endless black plane give identical onsets:

| R | black on white | white in black |
|---|---|---|
| 5 | 11,648 | 11,648 |
| 10 | 2,808 | 2,808 |
| 20 | 7,592 | 7,592 |
| 30 | 14,560 | 14,560 |
| 50 | 10,088 | 10,088 |

Not close. Identical, every time. The reason is a symmetry of the rule: swap every colour and
mirror left for right, and the trajectory is the mirror image. A hole in black is the same object
as a blob on white seen through that mirror. Nothing is special about black; what matters is that
there is a boundary between two regions, not which region is which.

**A solid block does not care how big it is.** With the ant at the centre of a solid black square
of half-width L, the onset is 10,088 for L = 500, 600, 1,000 and for the infinite black plane,
with 800 cells flipped, every time. The ant never reaches the edge before it highways, so the
size of the block is not a variable. The certificate fails on the solid block, correctly, because
the road built inside it reaches the block's edge and is destroyed.

**Independent replication.** A second implementation, written from the descriptions in the
programme's results files rather than from its code, run on fresh seeds, reproduced the structural
results:

| claim | programme | independent run |
|---|---|---|
| road starts outside the material | 820 of 820 (version 2) | 160 of 160 (40 each at k = 8, 16, 32, 64) |
| distance past the edge constant in k | maximum-radius 24 to 26 | 32 to 34 |
| radius increments | all +1 | 549 events, all +1, no other value |
| t against R exponent | 3.0 at k = 8 falling to 2.0 at k = 128 and above | 2.86 pooled at small k, 2.53 to 3.22 per run |
| black disc = white disc | identical at R = 5 to 50 | identical at R = 5 to 50 |
| solid block onset independent of L | 10,088 at every L | 11,129 at every L (50 to 400) |
| one black cell always highways | Ke's theorem | 8 of 8 onsets, 2,393 to 23,713 |

The replication's exponent of 2.86 pooled was measured on small clouds, where version 2 now puts
the exponent at 2.8 to 3.0, so the two agree; version 1 read the same two numbers as a
disagreement about a constant because it did not vary the cloud size. The absolute distance past
the edge differs by 8 to 10 cells because the replica's detector places the onset about ten
periods later, and that convention dependence is stated in section 2 and is not going away. What
is convention-free is the invariance across four orders of magnitude and the fact that the road
always starts outside.

## 12. What version 1 claimed, and what this version withdraws

Version 1 of this paper went out on the morning of 13 December 2026. A falsification battery ran
the same afternoon and broke two of its four new results and reduced a third to a tautology. This
section is the accounting. Nothing here is quietly dropped.

| version 1 claim | status in version 2 | the measurement that changed it |
|---|---|---|
| The road forms 22 cells outside the material, invariant in size. | **Kept, with both measures named.** Maximum-radius 24 to 26 cells, onset position 10 to 11 cells, across 33,024 to 33,562,624 black cells. | 820 runs recording both measures on the same run. The 22 was the maximum-radius measure under version 1's onset convention; the quantity it was described as is the onset-position measure and is 10 to 11. |
| The exit distance is where the road forms. | **Promoted to a necessity result.** The road needs about 19 cells of clear plane; below 13 it does not form in 240 runs. | 780 corridor runs at m = 4 to 32, plus 480 at two other material sizes. |
| The reachable radius grows by exactly one cell, 495 events, no exception. | **Withdrawn as a result. Kept as one remark.** | A pure random walk produces 16,440 of them with no rule and no material. It is a theorem of the Chebyshev metric on a unit-step walk. |
| The cost of a ring is heavy tailed and grows with the ring; mean 1,489 at radius 41. | **Withdrawn for the typical ring.** Median 2 to 6 steps at every radius from 10 to 3,000; 54 to 63 per cent of waits are 6 steps or fewer; Hill index falls 0.97 to 0.49. | 457,419 dwells at radii above 1,100. Version 1's mean was the largest few waits in a sample of twelve divided by twelve. |
| t against R grows as R^2.27, the same for all densities and shapes. | **Withdrawn as a constant. Replaced by a curve.** 3.0 at k = 8 falling to 2.0 by k = 128 and flat at 2.0 to k = 4096. | 1,180 runs at fourteen sizes. Version 1's invariance test held k fixed at 48, the wrong variable. |
| The 2.27 against the 0.80 onset slope is a gap with three candidate explanations. | **Withdrawn. There is no gap.** At the escape radii the exponent is 2.0, which predicts cells^1.0; the rest is the lag. | Local slopes of log t against log R in six windows from radius 5 to 4,000, all 1.91 to 2.03. |
| The additive escape-plus-lag form fits five medians within 10 per cent. | **Kept and extended.** Fits k = 512 to 4096 with r squared 0.994 and extrapolates to k = 8192 within 5 per cent. | 820 new runs, sixteen times the k range. The fitted lag moves from 180,370 to 507,432. |
| No usable precursor. | **Kept and sharpened.** The cage prefix carries no information beyond the material's size, and the size law alone does as well. | 700 runs trained and tested on disjoint sizes, with a size-law control. |
| The detector's periodicity caveat is open. | **Narrowed.** 819 of 820 runs pass a 20-period read-pattern certificate, and the one failure is a real detector false positive. | 820 certificates, plus the battery's 90. |
| The road forms outside the material. | **Kept and strengthened.** 820 of 820, six shapes, an unbounded wall, 33.5 million cells. | New runs and the battery's shape families. |
| The infinite cloud gives a bound, not a proof. | **Kept, and now explained.** An infinite cloud has no clear plane, so it is the limit of the clearance result rather than an anomaly. | No new run; the corridor result supplies the reading. |

Three claims are withdrawn outright and one is demoted. The paper's weight now sits on the
clearance threshold, the distance invariance with both measures named, the exponent curve, the
diffusive escape, and the additive form, in that order.

## 13. Errors made and corrected

Version 1 listed five errors. The battery added four more, of which one is this programme's own
mistake repeated one level up, and it is the most instructive of the nine.

**A conclusion drawn from 15 runs, by the paper that warns about it.** Version 1's central
methodological lesson was that medians from 8 to 24 runs of a heavy-tailed distribution are
worthless. The battery's author then took a first pass at the largest sizes with 15 runs at
k = 2048 and 40 at k = 4096, saw the onset-to-cells ratio turn upward, and wrote a prediction
that the additive form would fail. With 60 and 90 runs the ratio falls monotonically and the form
extrapolates to k = 8192 within 0.3 per cent. The error was caught by running more, in the same
afternoon, and it is reported here rather than deleted because it is the trap this programme
keeps falling into. This paper's own rerun repeated it in a milder form: 60 runs at k = 4096 gave
a median of 13,622,752, and 120 runs gave 12,121,512, a 12 per cent move from doubling the
sample.

**A prediction calibrated to the wrong quantity.** The battery predicted the bounding-box distance
would be 22 plus or minus 6 for every shape family. It is 1 to 11, because the bounding box of a
concave or multi-piece shape is much larger than the material. The prediction had been calibrated
to version 1's number without checking which quantity that number measured, which is the same
error section 2 is written to prevent.

**A collapse test that cannot work on lattice data.** The battery's dwell-collapse test rescaled
each band by its median and computed a Kolmogorov distance. With dwells concentrated on 2 and 6,
dividing by 2 or by 6 puts adjacent bands on different lattices and inflates the distance whatever
the shape. The conclusion was right and the statistic was weak; section 8 states what carries the
result instead.

**An exponent measured over two decades and treated as a constant.** Version 1 fitted t against R
over radii 2 to about 80, which on a small cloud is the whole of the cage and on a large cloud is
the first 4 per cent of it. Extrapolating that to radius 2,048 was an extrapolation of an order of
magnitude in R, and version 1 listed it as one of three candidate explanations for its own gap
rather than as the answer.

Version 1's five errors stand as recorded and none is reopened: the depth scale that was exactly
half, the truncation test that asked the wrong question, the two conclusions drawn from single
runs of a heavy-tailed distribution, the generator that ignored its own density argument, and the
detector conventions with the memory-ring bug. The depth-scale error is worth repeating in one
line because it is the same species as the error in section 2: two implementations of the same
definition have to fix a convention before their numbers can be compared, and r squared cannot
catch a constant factor.

**One further correction to the programme document rather than to the runs.** Its active-core
numbers were measured with an unbounded future against a bounded run, so they were dominated by
the ant's own travel during the lookahead. Corrected, the highway's footprint is a band about 10
cells wide and the transient depth is the quantity A of section 10.

## 14. What is new

After the literature check, and after the battery, the honest list is this.

**New, as far as the search found.**

1. *The clearance threshold.* A cloud needs about 19 cells of clear plane on each side before a
   highway can form at all: 0 of 60 runs at m = 12, 35 of 60 at 20, 60 of 60 at 26 and above, with
   a logistic 50 per cent point at 19.3 cells (18.8 to 19.7) and the open-plane timing restored
   above the threshold. The exit distance is a requirement, not a description. No published
   statement of this was found. It is the strongest result in either version of this paper.
2. *The distance invariance, with both measures named.* In 820 runs spanning 33,024 to 33,562,624
   black cells the road formed outside the material in every run, at a maximum-radius distance of
   24 to 26 cells and an onset-position distance of 10 to 11. Six shape families and an unbounded
   wall give the same nearest-cell distance, 9 to 10.5. No published measurement of this quantity
   was found.
3. *The size dependence of the cage exponent.* 3.00 at k = 8 falling to 2.0 at k = 128 and flat
   there to k = 4096, measured on 1,180 runs. This is a crossover the literature does not have,
   and it explains a discrepancy version 1 reported as unexplained.
4. *The non-scaling dwell distribution.* The bulk of the per-ring cost is constant at 2 to 6 steps
   from radius 10 to 3,000 while the Hill index falls to 0.49. The transient is a sum dominated by
   rare catastrophes. That reframes the mechanism.
5. *The additive decomposition, and the end of the wave.* Onset is a diffusive escape term plus a
   lag that grows slowly, which explains why the local slope wanders instead of settling, and a
   two-parameter fit reproduces the medians from k = 512 to 4096 and extrapolates to k = 8192
   within 5 per cent. The size range is also new: the largest published computational sweep found
   goes to 512 by 512 boxes, which is 256 times smaller in area than the largest cloud here.
6. *The certificate.* 909 of 910 cloud runs pass a 20-period read-pattern certificate, and the one
   failure is a detector false positive the certificate caught. That retires most of version 1's
   own caveat and is available to anyone as a stronger detector.
7. *The half-plane.* An unbounded wall leaves the exit distance at 10 cells and inflates the lag to
   a median of 929,136 steps. The invariant and the lag are separable, and this separates them.
8. *A bound from an infinite configuration.* No highway within 4,000,000,000 steps at density 0.5,
   and none within 10^9 at two other seeds and at densities 0.25 and 0.75.
9. *The negatives.* No bounded active core, no fixed lookahead bound, no small gateway set, no
   usable precursor, no gradient for targeted search, and a round decomposition with no scale
   structure. The cage-prefix test now has a control that shows the apparent predictive power is
   size inference.

**Confirmations, not new.** That every finite configuration tested reaches the highway, and that
transients run from about 10^3 to 10^5 steps, are published. The onset distribution's shape and
its insensitivity to density are published, in smaller samples. The 22 boarding phases are proved.
The one-black-cell case is proved in Lean. Black and white material being equivalent is an
elementary consequence of the rule's mirror symmetry. The solid block's onset being independent of
its size follows from the ant never reaching the edge first.

**What this paper does not claim.** It does not claim a step toward the conjecture. It does not
claim that the highway conjecture is true, or that the infinite cloud never highways. It does not
claim that the exponent 0.80 is an asymptotic law, and it does not claim that the exponent curve
has reached its asymptote at 2.0, only that it is flat to within 0.05 from k = 128 to k = 4096. It
does not claim that the clearance threshold is exactly 19.3 cells on any other implementation,
since section 2 shows how far a convention can move a distance of this kind. The conjecture
quantifies over every finite configuration; 820 runs, or 41 million, say nothing about that class.

## 15. What would falsify each claim

- *Clearance threshold.* A highway forming in a corridor of 12 cells or fewer of clear plane, or a
  50 per cent point that moves by more than 3 cells when the material size changes by a factor of
  16. The second is partly observed already: the point does move, from 22.5 at k = 8 to 18.2 at
  k = 128, which is why the claim is stated as a property of the road's footprint rather than as a
  universal constant.
- *Distance invariance.* Any run whose road forms inside its material, or a median distance that
  trends with k. Not observed in 820 runs plus 160 independent ones, on either measure.
- *Exponent curve.* An exponent at large k that departs from 2.0 by more than 0.1, or a return of
  the size dependence above k = 4096. The flat segment is 1.959 to 2.082 over six sizes.
- *Dwell.* A median wait that rises with radius, or a Hill index that stays above 1 as the radius
  grows. Both are the opposite of what is observed.
- *Additive decomposition.* A lag that keeps growing past k = 8192 instead of growing slowly, or an
  onset-to-cells ratio that stops falling. The ratio falls from 1.92 at k = 128 to 0.36 at k = 4096.
- *Infinite cloud bound.* A highway inside a few times 4 times 10^9 steps at density 0.5.
- *Negatives.* A depth bound that holds both at fixed lookahead and over the unbounded future; a
  gateway set whose count stops growing with the sample; a precursor whose per-run spread falls
  below its amplitude; a cage feature that beats the size law on held-out sizes.

**The tests this programme would run next, in order.**

1. The corridor sweep at k = 512 and 2048, to see whether the threshold keeps falling toward the
   road's own width as the material grows, or settles at about 18.
2. A corridor with a shaped obstruction rather than a flat wall, to test whether the requirement is
   clear plane or clear plane of a particular shape.
3. The lag at k = 8192 and 16384 with enough runs to put an interval on it that is narrower than a
   factor of 2, which is the single measurement this programme is worst at.
4. A proof of permanence rather than a certificate: the induction on the strip of section 9, with
   the 19-cell clearance as the base case.

## 16. Reproduction

Everything in this paper comes from the accompanying archive
`langton-ant-paper-v2-2026-12-13.zip`.

- `src/ant.c`, the simulator, C99, about 230 lines: `gcc -O2 -o ant ant.c -lm`.
- `analysis/analyze_v2.py`, every number in sections 5 to 10 and 13 except those the battery
  produced, writing `report_v2.txt` and `results_v2.json`.
- `out/V2S_k*.jsonl`, the 820 size-study runs, one JSON object per run, with the full record-event
  list.
- `out/V2C_m*.jsonl`, the 780 corridor runs at k = 32, `out/V2CK_k*_m*.jsonl`, the 480 corridor runs
  at k = 8 and 128, and `out/V2OPEN_k*.jsonl`, the 140 open-plane controls.
- `out/report_v2.txt`, the analysis output, which is the source of every table in this paper.
- `battery/`, the battery's own results files, `results.json`, `t10_final.json` and its predictions,
  from which sections 5, 7, 8, 9 and 10 take their reused numbers.

To rebuild: `cd src && gcc -O2 -o ant ant.c -lm`, then rerun the loops recorded in
`analysis/run_v2.sh`, then `python3 analysis/analyze_v2.py`. Every run is deterministic in its
seed, so any line of any JSONL reproduces from the command line the JSON itself records in its
shape, k, dens and seed fields. Total compute for this paper is about six minutes of one core for
the 2,220 new runs, plus the battery's 1,850 runs and version 1's 10,000-run distribution.

---

## References

Boon, J. P. (2001). How fast does Langton's ant move? *Journal of Statistical Physics* 102,
355-360.

Bunimovich, L. A. and Troubetzkoy, S. E. (1992). Recurrence properties of Lorentz lattice gas
cellular automata. *Journal of Statistical Physics* 67, 289-302.

Dirgova Luptakova, I. and Pospichal, J. (2015). How random is spatiotemporal chaos of Langton's
ant? *Journal of Applied Mathematics, Statistics and Informatics* 11, 5-13.

Etse, K. R. (2026). How long can the escaping ant be confined? arXiv:2606.26677.

Gajardo, A., Lutfalla, V. and Rao, M. (2025). Ants on the highway. arXiv:2409.10124,
doi:10.1007/s11047-025-10018-9.

Gajardo, A., Moreira, A. and Goles, E. (2002). Complexity of Langton's ant. *Discrete Applied
Mathematics* 117, 41-50. arXiv:nlin/0306022.

Gale, D., Propp, J., Sutherland, S. and Troubetzkoy, S. (1995). Further travels with my ant.
*Mathematical Intelligencer* 17, 48-56. arXiv:math/9501233.

Gathellier, S. (2026). The 22 boarding phases of the highway of Langton's ant. Zenodo,
doi:10.5281/zenodo.24224324.

Ke, H. (2026). Every one-black-cell Langton ant reaches the period-104 highway: a Lean-checked
proof. kehao.me/papers/langtons-ant-one-black, code at github.com/kehao95/langtons-ant-core.

Langton, C. G. (1986). Studying artificial life with cellular automata. *Physica D* 22, 120-149.

Lutfalla, V. (2025). Sideways on the highways. arXiv:2505.05426.

Lutfalla, V. (2025). The LLLR generalised Langton's ant. arXiv:2506.10482.

OEIS A261990, colour of the cell Langton's ant touches on its n-th step (onset 9,977).

OEIS A282425, maximum number of steps Langton's ant can make confined to an n by n grid.

Stewart, I. (1994). The ultimate in anty-particles. *Scientific American* 271, 104-107.

Tokarz, K. (2018). Dynamics of Langton's ant allowed to periodically go straight. arXiv:1807.08789.

Troubetzkoy, S. (1997). Lewis-Parker lecture: the ant. *Alabama Journal of Mathematics* 21, 3-15.

Unpublished: evanmack45/langtons-ant-highway, GitHub, created 19 September 2026. 41,835,387
simulated configurations, all highwayed; exhaustive enumeration of boxes up to 5 by 5; random
boxes to 512 by 512. Not peer reviewed.

Unpublished: matpic.com, "An ant that builds a highway", an essay reporting 60 random starts.
