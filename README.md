# Learn Python Using AI

The code for the video **Learn Python Using AI**, part of the beginner series on the Coder World YouTube channel.

In the video, we use an AI assistant as a learning tool: we ask it for one small piece of code with a clear prompt, go through the code line by line, and run it. Along the way we build a small but real project: an **Expense Tracker** that runs in the terminal.

Every program here was run on **Python 3.15.3**. Everything also works on Python 3.12 and newer.

## What you need

- Python 3.15 from https://www.python.org/downloads/ (on Windows, python.org points you to the Python install manager)
- Any editor: VS Code with the Python extension, or PyCharm
- A terminal. Check your install with `python3 --version` (on Windows: `python --version` or `py --version`)

## How to run the code

Every lesson is a single file. Open a terminal in its folder and run it:

```bash
cd lessons/02-variables
python3 variables.py
python3 challenge.py
```

On Windows, type `python` or `py` instead of `python3`.

## Lessons

| Folder | Topic | Files |
|---|---|---|
| `lessons/01-hello` | Your first program, comments, `print()`, the interactive shell | `hello.py` |
| `lessons/02-variables` | Variables and types: `str`, `int`, `float`, `bool`, `type()`, f-strings, converting types, `input()` | `variables.py`, `greet.py`, `challenge.py` |
| `lessons/03-strings-numbers` | Maths operators, comparisons, string methods, indexing and slicing, number formatting | `strings_numbers.py`, `challenge.py` |
| `lessons/04-conditions` | `if` / `elif` / `else`, `match`, `and` / `or` / `not` | `conditions.py`, `challenge.py` |
| `lessons/05-loops` | `for` with `range()`, looping over a list, `enumerate()`, `while` | `loops.py`, `challenge.py` |
| `lessons/06-lists-dicts` | Lists and dictionaries, `get()`, `items()`, a list of dictionaries | `lists_dicts.py`, `challenge.py` |
| `lessons/07-functions` | `def`, parameters, `return`, docstrings, default values | `functions.py`, `challenge.py` |

Each `challenge.py` is the solution to the "Your turn" challenge from that lesson. Try it yourself first.

## Project: the Expense Tracker

| Step | New idea | What changes |
|---|---|---|
| `project/step1-list` | A list of dictionaries | `add_expense()` and `show_expenses()` print a neat table with a total |
| `project/step2-menu` | A menu loop, `try` / `except` | Add and show expenses from the keyboard. Bad amounts get a friendly message and another try |
| `project/step3-summary` | Totals per category | Totals for each category, biggest first, with a percentage, and a budget check |
| `project/step4-files` | Files with the `csv` module | Saves to `expenses.csv` when you quit and loads it when you start |
| `project/step5-classes` | Classes and modules | `tracker.py` holds the `Expense` and `Tracker` classes, `main.py` holds the menu. Long item names fit the table |

Run a step from its own folder:

```bash
cd project/step5-classes
python3 main.py
```

`project/step5-classes` is the finished app.

## Mistakes, on purpose

The `mistakes` folder holds small programs that **fail on purpose**, so you can see real error messages:

- `oops1_quote.py`: `SyntaxError: unterminated string literal`
- `oops2_indent.py`: `IndentationError: expected an indented block`
- `oops3_typo.py`: `NameError: name 'pritn' is not defined. Did you mean: 'print'?`
- `oops4_type.py`: `TypeError: can only concatenate str (not "int") to str`
- `oops5_made_up.py`: `AttributeError: 'list' object has no attribute 'sum'` (a method an AI might invent). `oops5_fixed.py` is the fix

## Learning with AI: good habits

1. Say you're a beginner and name the Python version in your prompt.
2. Ask for one small piece at a time, and ask for an explanation of each line.
3. Ask "what could go wrong?"
4. Run every piece of code. If you haven't run it, you don't know it works.
5. Paste errors back and ask what they mean.
6. Never paste passwords, keys or private company code into an AI tool.

All the prompts from the video are in [PROMPTS.md](PROMPTS.md).

## Keep learning

- Subscribe to Coder World on YouTube: https://www.youtube.com/@CoderWorld-o8l
- Practise Python in short, game-style lessons with the Coder World app: [iOS](https://apps.apple.com/app/id6755934255) and [Android](https://play.google.com/store/apps/details?id=com.coderulagam.tech)
