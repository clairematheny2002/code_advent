# Advent of Code 2026 ⭐

Hello! Welcome to my dumping ground for Code Advent 2026! Trying to sharpen up my skills and here is everything involved!

[Advent of Code](https://adventofcode.com/2026) is a series of holiday-themed programming puzzles - what a way to get in the XMAS spirit!. A new one drops each day, with two parts to solve.

The idea is to do one a day. Am I actually doing one a day? No! But I would like to work through them all eventually. 

## A small disclaimer

This is not the most technically sound thing you'll ever see. Not every part is solved in the most efficient or cleanest way, and I know and acknowledge this - so please don't judge this as the BEST of my abilities. My goal was just to get through to working solutions. If it runs and I get the star, I'm happy :) If I have time and capacity, I'll circle back for a littel Day 2 clean-up action.

## How it's organized

```
.
├── src/
│   ├── day_X/
│   │   └── main.py
│   ├── day_X/
│   │   ├── src/
│   │   │   └── main.py
│   │   └── tests/
│   │       └── test_dayX.py
│   
└── pyproject.toml
```

- Each day gets its own folder inside `src/`.
- `main.py` is where that day's solution lives.
- `input.txt` is my puzzle input. It goes next to `main.py`, but it isn't included here bc of Code Advent rules
- `tests/` is where tests go if I need them.
- `pyproject.toml` holds the Python project setup.

Not the most perfect or consistent structure, but sorting out best practices as I go.

## Running a solution

Grab your own input from the Advent of Code site, save it as `input.txt` next to `main.py`, then run it from that folder:

```bash
cd src/day_three/src
python main.py
```

To run tests (from the top of the repo):

```bash
python -m pytest src/day_X/tests
```

