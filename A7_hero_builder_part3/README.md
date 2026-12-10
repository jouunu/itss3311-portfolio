# Hero Builder Part 3: Battle Report

## What it does
This Python program simulates a hero's battle and prints a battle report. It then will ask for the hero's level, and how many rounds they fought, rolls damage each round, and shows the total and average damage. It doesn't crash on bad input, a missing save file, or 0 rounds.

## How to run it
1. Make sure Python 3 is installed.
2. Download the `hero_builder_part3.py` file.
3. In a terminal, run: `python hero_builder_part3.py`
4. Enter a level (1-20) and the number of rounds when asked.

## Screenshot
![Hero Builder running](screenshot_hero_build_part3.png)

## AI and outside help
I used Copilot for one debugging hint and Claude AI to review my finished code against the checklist. I wrote the code myself.

## Discussion
Code should raise an exception when a problem comes from outside the program and is to be expected (invalid user input or a missing file).
In such cases, the program is built to handle the error and continue running.
An assertion should be used when a condition displays a bug in the code itself, as in my roll_damage() function, where a negative bonus means the program has been coded not correctly. 
Failing immediately in that situation makes the bug easier to find and fix.
