# Grade Calculator

A simple Python program that calculates a student's final grade based on midterm and final exam scores.

## How it works

- Midterm contributes 40% to the final grade
- Final exam contributes 60% to the final grade
- If the final exam score is below 35, the student automatically fails
- If the average is below 35, the student fails regardless of the final score

## Features

- Calculates weighted average
- Assigns letter grades (AA, BB, CC, etc.)
- Determines pass/fail status based on university rules
- Displays results in the terminal

## Grading Scale

- 85 - 100 → AA (Pass)
- 70 - 84 → BB (Pass)
- 55 - 69 → CB (Pass)
- 45 - 54 → CC (Pass)
- 35 - 44 → DC (Fail)
- Below 35 → FF (Fail)

## How to Run

## bash
python grade_calculator.py