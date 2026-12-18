"""Python Basics: a guided lesson you can run.

Run it from a terminal in this folder:
    py lesson.py

Read this file next to the output. Change a value, save, and run again!
"""


def banner(number, title):
    """Print a simple section heading."""
    print()
    print("=" * 52)
    print(f"LESSON {number}: {title}")
    print("=" * 52)


# ------------------------------------------------------------------
# 1. print() asks Python to show something on the screen.
#    Text in quotes is called a "string".
# ------------------------------------------------------------------
banner(1, "print() - talking to Python")
print("Hello, world!")
print("Python can do math: 2 + 3 =", 2 + 3)
print("You can print several things:", "age", 12)

# ------------------------------------------------------------------
# 2. Variables are named boxes that hold a value.
#    You create one with: name = value
# ------------------------------------------------------------------
banner(2, "Variables - named boxes for values")
name = "Alex"         # text (a "string")
age = 12              # whole number (an "int")
height = 1.45         # decimal number (a "float")
likes_python = True   # True or False (a "bool")

print("name =", name)
print("age =", age)
print("Next year age will be", age + 1)
print("height =", height)
print("likes_python =", likes_python)

# ------------------------------------------------------------------
# 3. Strings are text. You can join them, measure them, and
#    put variables inside them with an f-string.
# ------------------------------------------------------------------
banner(3, "Strings - working with text")
first_name = "Ada"
last_name = "Lovelace"

full_name = first_name + " " + last_name
print("Full name:", full_name)
print("Letters in first name:", len(first_name))
print(f"{first_name} is learning Python.")  # the f makes {} work

# ------------------------------------------------------------------
# 4. Numbers: + add, - subtract, * multiply, / divide.
#    // gives whole-number division and % gives the remainder.
# ------------------------------------------------------------------
banner(4, "Numbers - doing math")
apples = 10
friends = 3

print("10 + 3 =", apples + friends)
print("Each friend gets", apples // friends, "whole apples")
print("Apples left over:", apples % friends)
print("2 to the power of 5:", 2 ** 5)
print("A $19.99 item with 8% tax:", round(19.99 * 1.08, 2))

# ------------------------------------------------------------------
# 5. if / elif / else lets Python choose what to do.
#    Only one branch runs. Indentation (the spaces) matters!
# ------------------------------------------------------------------
banner(5, "if / elif / else - making choices")
temperature = 28

if temperature > 30:
    print("It is hot! Stay hydrated.")
elif temperature > 20:
    print("Nice weather!")
else:
    print("A bit chilly. Grab a jacket.")

# ------------------------------------------------------------------
# 6. Lists hold several values in order.
#    Counting starts at 0. The last item is at -1.
# ------------------------------------------------------------------
banner(6, "Lists - keeping things in order")
fruits = ["apple", "banana", "cherry"]

print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])
print("How many fruits:", len(fruits))

fruits.append("mango")  # add to the end
print("After adding mango:", fruits)

# ------------------------------------------------------------------
# 7. for loops repeat work for every item.
#    range(1, 6) gives 1, 2, 3, 4, 5 (it stops before 6).
# ------------------------------------------------------------------
banner(7, "Loops - repeating work")
for fruit in fruits:
    print("I like", fruit)

print()
for number in range(1, 6):
    print(f"{number} squared is {number ** 2}")

# ------------------------------------------------------------------
# 8. Functions are reusable recipes.
#    Define one with def, give it inputs, and send back a result
#    with return. Nothing happens until you call it.
# ------------------------------------------------------------------
banner(8, "Functions - reusable recipes")


def greet(person):
    return f"Hi, {person}! Welcome to Python."


print(greet("Sam"))
print(greet("Riley"))

# ------------------------------------------------------------------
# 9. Dictionaries store pairs: a key -> a value.
#    Great for labeled data, like a name and a score.
# ------------------------------------------------------------------
banner(9, "Dictionaries - labeled data")
scores = {"Ada": 10, "Sam": 7, "Riley": 9}

print("Ada's score:", scores["Ada"])
scores["Sam"] = 8  # update Sam's score
print("All scores:", scores)

for person, score in scores.items():
    print(f"{person}: {score} points")

# ------------------------------------------------------------------
# Putting it together: a function + a loop + a dictionary.
# ------------------------------------------------------------------
banner(10, "Putting it all together")


def passed(score):
    return score >= 8


for person, score in scores.items():
    result = "pass" if passed(score) else "try again"
    print(f"{person} -> {result}")

print()
print("=" * 52)
print("Nice work! Now open practice.py, fill in the blanks, and run:")
print("    py practice.py")
print("=" * 52)
