# Number Guessing Game

A simple Python terminal game where the computer chooses a random number between 1 and 100, and the player tries to guess it before running out of attempts.

## Features

- Random number generation using `random.randint()`
- Difficulty levels:
  - Easy: 10 guesses
  - Medium: 7 guesses
  - Hard: 5 guesses
- Feedback after each guess: `Too High` or `Too Low`
- Remaining guesses counter
- Hint after 3 wrong guesses
- Saves winning scores to `scores.txt`
- Shows a simple leaderboard

## How to Run

In Bash, from the project folder, run:

```bash
python main.py
```

If you are using a virtual environment on Windows Bash, activate it first:

```bash
source .venv/Scripts/activate
```

Then run:

```bash
python main.py
```

## Files

- `main.py` - the game code
- `scores.txt` - created automatically when a player wins
- `__pycache__/` - created automatically by Python and can be ignored

## How Scoring Works

Your score is based on how many guesses you have left after winning. The more guesses remaining, the higher your score.
