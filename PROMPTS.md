# Prompts used in the video

These are the prompts from *Learn Python Using AI*, in the order they appear. Your AI assistant may write slightly different code than the code in this repo, and that's fine: compare its answer with the code here, run it, and ask follow-up questions.

**Prompt template:** say you're a beginner, name the Python version, ask for one small thing, ask for an explanation of each line, and ask what could go wrong.

## How to use AI to learn

**Prompt template we'll reuse**

```text
I'm a beginner learning Python 3.15.
Write a small program that <does one thing>.
Keep it simple and use clear names.
Then explain each line in simple words,
and tell me what could go wrong.
```

## Lesson 1: Hello, Python

**Lesson 1 prompt**

```text
I'm a beginner learning Python 3.15.
Write a program called hello.py that prints two lines.
Explain each line in simple words.
```

## Reading error messages

**Ask the AI to explain an error**

```text
I'm a beginner learning Python 3.15. I got this error:

TypeError: can only concatenate str (not "int") to str

on this line:  print(age + 1)

Explain what it means and show me two ways to fix it.
```

## Lesson 2: Variables and types

**Lesson 2 prompt**

```text
I'm a beginner learning Python 3.15.
Show me variables with the main types: str, int, float and bool.
Show how to change a variable, how to use an f-string,
and how to convert between types. Explain each line.
```

**Follow-up question**

```text
Why does input() always give me a string?
And what is the difference between / and // in Python?
```

## Lesson 3: Numbers and strings

**Lesson 3 prompt**

```text
I'm a beginner learning Python 3.15.
Show me the maths operators, comparisons,
useful string methods, indexing and slicing,
and how to format numbers in an f-string.
Explain each line.
```

## Lesson 4: Conditions

**Lesson 4 prompt**

```text
I'm a beginner learning Python 3.15.
Given a score out of 100, print pass or fail,
find the letter grade with if / elif / else,
pick a comment with a match statement,
and show and, or, not. Explain each line.
```

## Lesson 5: Loops

**Lesson 5 prompt**

```text
I'm a beginner learning Python 3.15.
Show me a for loop with range, a loop over a list of scores
that finds the total and the highest score, enumerate,
and a while loop countdown. Explain each line.
```

**Follow-up question**

```text
What happens if I use scores[5] in this program?
The list has 5 items.
```

## Lesson 6: Lists and dictionaries

**Lesson 6 prompt**

```text
I'm a beginner learning Python 3.15.
Show me how to use a list (add, remove, sort)
and a dictionary (add, read, loop over items),
then a list of dictionaries. Explain each line.
```

## Lesson 7: Functions

**Lesson 7 prompt**

```text
I'm a beginner learning Python 3.15.
Split this score code into small functions:
greet, average, letter_for and stars,
with docstrings and a default parameter.
Explain each line.
```

## Project: plan the Expense Tracker

**Ask for a plan first**

```text
I'm a beginner learning Python 3.15.
I want to build an expense tracker that runs in the terminal.
Split it into 5 small steps that each teach one new idea.
Don't write the code yet. Just give me the plan.
```

## Step 1: A list of expenses

**Step 1 prompt**

```text
I'm a beginner learning Python 3.15.
Store expenses in a list of dictionaries.
Each expense has an item, a category and an amount.
Write add_expense and show_expenses functions,
and print the expenses as a neat table with a total.
Explain each line.
```

**Follow-up question**

```text
Why do we pass the expenses list into add_expense
instead of just using the expenses variable directly?
```

## Step 2: A menu and safe input

**Step 2 prompt**

```text
Add a menu loop to my expense tracker:
1) Add  2) Show  0) Quit.
Read the item, category and amount with input().
If the amount is not a number, or not above 0,
show a friendly message and ask again.
Explain try and except in simple words.
```

## Step 3: Totals and a budget

**Step 3 prompt**

```text
Add a summary to my expense tracker:
the total for each category, biggest first,
with its share of the total as a percent.
Then compare the total with a budget of 100
and print how much is left, or how much I'm over.
Explain each line.
```

**Follow-up question**

```text
Explain this line like I'm a beginner:
sorted(totals, key=totals.get, reverse=True)
```

## Step 4: Saving to a file

**Step 4 prompt**

```text
Save my expenses to a CSV file when I quit,
and load them again when the program starts.
Use the csv module. If the file doesn't exist yet,
start with an empty list instead of crashing.
Explain each line, and explain the with statement.
```

## Step 5: Classes and modules

**Step 5 prompt**

```text
Refactor my expense tracker into two files.
tracker.py: an Expense class that refuses amounts of 0 or less,
and a Tracker class with add, total, by_category, save and load.
main.py: the menu. Keep the same CSV format.
Also make the item column wide enough for long names.
Explain classes, self and __init__ in simple words.
```

## The finished app and next steps

**Ask for a code review**

```text
Review my expense tracker (tracker.py and main.py).
I'm a beginner learning Python 3.15.
What could go wrong? What would you improve first?
Explain why, and keep each suggestion small.
```
