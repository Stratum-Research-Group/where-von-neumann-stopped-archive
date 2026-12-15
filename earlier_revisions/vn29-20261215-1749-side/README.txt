vn29-20261215-1749-side.zip
Two probes that need your machine, and one index.

What is inside

  README.txt                        this file
  00_index.txt                      every open item, one page, his or ours
  01_fig46_vertical_advance.txt     item 1: Figure 46, the stage (b) and (c) schedules
  02_fig42a_crossing_organ.txt      item 2: Figure 42(a) run as an organ
  probe01_arm46_schedule.py         the Figure 46 probe
  probe02_crossing_phase.py         the Figure 42(a) probe
  results/                          one run of each, at the defaults, on 15 December

What it runs against

  The stage-two package vn29_stage2_figure_fidelity.zip, already in your Gmail. vn29.py there
  is the simulator; crossing.py there holds the Figure 42(a) transcription. Both probes import
  them. Neither reimplements the transition rule, the arm or the organ.

  Point --pkg at the folder that holds vn29.py, and crossing.py for probe 02. If you unzip
  this beside those files, leave --pkg off.

The commands

  python3 probe01_arm46_schedule.py --pkg DIR --tier 1     under a second
  python3 probe01_arm46_schedule.py --pkg DIR --tier 2     about 15 seconds
  python3 probe01_arm46_schedule.py --pkg DIR --tier 3     about 50 seconds
  python3 probe01_arm46_schedule.py --pkg DIR --tier 4     about three hours
  python3 probe02_crossing_phase.py --pkg DIR              under a second

  Every tier writes a table to probe01_results.txt (or the file named by --out). Probe 02
  writes probe02_results.txt and probe02_trace.txt.

What to send back

  probe01_results.txt from each tier you run, probe02_results.txt and probe02_trace.txt, and
  the wall time printed beside each "best over N runs" row.

What is in results/

  One run of each probe here on 15 December, at the defaults: probe 01 tiers 1, 2 and 3, and
  probe 02 at 160 steps with its trace. They are there so your run has something to compare
  against, not as the answer to either item.
