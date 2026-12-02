# Goalkeeper Stat Tracker

I built this Python program because I’m a goalkeeper coach and wanted to
use what I’m learning in Python to solve a problem I see in soccer.
This first version calculates a goalkeeper’s save percentage for a match.

## How it works

The program asks for the goalkeeper’s name, how many shots on target they
faced, and how many saves they made. It divides saves by shots on target
and displays the percentage to one decimal place.

If the goalkeeper faced zero shots on target, the program displays `N/A`.

## How to run it

With Python 3 installed, open a terminal in the project folder and run:

```bash
python3 gk_stat_tracker.py
```

## Example

A goalkeeper who makes 5 saves on 6 shots on target finishes with an
**83.3% save percentage**.

## What I practiced

- Using `input()` to collect information and `int()` to convert it to numbers
- Using `if` and `else` to handle a match with zero shots on target
- Using an f-string to format the percentage to one decimal place
