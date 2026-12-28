# GK Stat Tracker

I built this Python program to help coaches and scouts review one goalkeeper’s performance in a match. It calculates save percentage, goals allowed and average goal kick distance.

## Run the tracker

Open the Python script in a Python 3 editor and select **Run**. No additional packages are required.

1. Enter the keeper’s name, match date (YYYY-MM-DD), opponent and minutes played.
2. Enter shots on target and saves. The program displays save percentage and goals allowed.
3. Enter the number of goal kicks, then enter each distance in yards. The program displays the kick count and average distance.

The tracker runs one match at a time. It takes the date as text and does not save match history.

## Example match

A keeper faces 10 shots on target, makes 8 saves and takes three goal kicks of 35, 40 and 45 yards.

| Statistic | Calculation | Result |
| --- | --- | --- |
| Save percentage | 8 ÷ 10 × 100 | 80.0% |
| Goals allowed | 10 − 8 | 2 |
| Average goal kick distance | (35 + 40 + 45) ÷ 3 | 40.0 yards |

## How input validation works

- `get_nonnegative_int()` asks for whole numbers for shots, saves and goal kick counts.
- `get_nonnegative_float()` accepts decimal values for minutes played and kick distances.
- Each function uses `try` to convert the input. If conversion fails, `except ValueError` displays a message and the loop asks again. Negative numbers also trigger another prompt.
- A separate loop checks that saves do not exceed shots on target.

## Quick checks

| Try this | Expected behavior |
| --- | --- |
| Enter `ten`, then `10` for shots | Ask again, then accept 10 |
| Enter 11 saves after 10 shots | Ask for saves again |
| Enter 0 shots and 0 saves | Show N/A for save percentage and 0 goals allowed |
| Enter 0 goal kicks | Show N/A for average distance |
| Enter −5, then 42.5 for one kick | Repeat the same kick and count only 42.5 yards |

[Printable program flowchart](GK_Tracker_Flowchart.pdf)
