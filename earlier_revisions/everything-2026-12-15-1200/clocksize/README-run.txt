RUN THESE THREE COMMANDS, THEN THE FOURTH IF YOU WANT THE BOUNDARY, AND COMPARE THE NUMBERS.
Unzip into an empty folder and run from that folder. The script takes the clock size and,
optionally, the gate column: python3 clocksize.py <w> <h> [gcol]

1.  python3 clocksize.py 15 4
    Expect: perimeter 34, period 35, d pulses [33, 68, 103, 138, ...], gaps [35],
            d follows the period: YES, RESULT: PASS

2.  python3 clocksize.py 25 4
    Expect: perimeter 54, period 55, d pulses [43, 98, 153, ...], gaps [55],
            d follows the period: YES, RESULT: PASS
    This is the clock size the three-stage chain is being built on, so this one checks our
    choice before we build on it. The gate column defaults to the loop width plus five.

3.  python3 clocksize.py 8 4
    Expect: perimeter 20, period 21, d pulses [33, 54, 75, 96, ...], gaps [21],
            d follows the period: YES, RESULT: PASS

4.  python3 clocksize.py --boundary     (optional)
    Expect: stop at t=109 gives d at [33, 68, 103], count 3; stop at t=110 gives
            [33, 68, 103, 138], count 4; 3 pulses against 4: YES; RESULT: PASS
    This is the turn-off boundary to the single step: one step either side changes the count.

The turn-off inequality line is printed as information and is not part of PASS.

WHAT A FAILURE LOOKS LIKE: if the gaps do not equal the period, d is not inheriting the clock,
and the clock-tapped architecture is wrong. Send me the whole printed output for that command.
