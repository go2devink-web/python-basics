# Python Basics

A small hands-on Python lesson you can run on your own computer. No prior coding needed.

## What is Python?

Python is a programming language: you write instructions in a plain text file, and the computer follows them. This repo gives you a guided tour (`lesson.py`) and five short exercises with instant feedback (`practice.py`).

## Run it

Open a terminal in this folder, then:

1. Run the lesson:

   ```powershell
   py lesson.py
   ```

   If `py` does not work, try `python lesson.py` (or `python3 lesson.py` on Mac/Linux).

2. Open `practice.py` in any text editor (Notepad works), find each `TODO`, fill in your answer, save, and run:

   ```powershell
   py practice.py
   ```

   It prints `[PASS]` or `[TRY AGAIN]` for each task and gives you a score out of 5.

3. Read `lesson.py` next to its output. Change one value, save, and run again to see what changes.

## Files

| File | What it is |
| --- | --- |
| `lesson.py` | A runnable lesson: `print`, variables, strings, numbers, `if/else`, lists, loops, functions, and dictionaries. |
| `practice.py` | Five exercises checked automatically when you run the file. |
| `README.md` | This guide. |
| `WORKLOG.md` | A dated log of what changed and what could come next. |

## The basics in one minute

| Idea | Example | Plain meaning |
| --- | --- | --- |
| Show something | `print("Hello")` | Display text on the screen. |
| Variable | `age = 12` | Put a value in a named box. |
| String | `"Ada"` | Text in quotes. |
| Number | `3 + 4`, `10 / 2` | Math works like a calculator. |
| f-string | `f"Hi, {name}!"` | Text with variables inserted inside `{}`. |
| Choice | `if age > 10: ... else: ...` | Run different code depending on a condition. |
| List | `fruits = ["apple", "banana"]` | Several values in order, starting at position 0. |
| Loop | `for fruit in fruits:` | Repeat something for every item. |
| Function | `def greet(name): return "Hi " + name` | A reusable recipe with a name. |
| Dictionary | `scores = {"Ada": 10}` | Labeled values stored as `key: value`. |

Remember: in Python, indentation (the spaces at the start of a line) is part of the grammar. Lines inside an `if`, `for`, or `def` must be indented.

## Current status

Works with Python 3.11 or newer (tested with Python 3.11.9 and 3.13.1). `practice.py` starts intentionally unsolved so you can fill it in.

## Ideas for next steps

- Change the values in `lesson.py` and predict the output before running it.
- Add a new fruit to the list in `lesson.py`.
- Write a tiny number-guessing game using `input()` and `while`.
