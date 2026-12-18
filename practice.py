"""Practice: fill in the blanks, save, then run: py practice.py

Each task has a TODO comment. Replace the starter code with your answer.
When you run the file, Python checks your answers and tells you what to fix.
"""


def check(number, label, actual, expected):
    """Compare one answer with what we expected and show a friendly result."""
    if actual == expected:
        print(f"  [PASS] {number}. {label}")
        return 1
    print(f"  [TRY AGAIN] {number}. {label}")
    print(f"       expected: {expected!r}")
    print(f"       got:      {actual!r}")
    return 0


score = 0
total = 5

print("Python Basics practice")
print("Fill in the TODOs in this file, save, then run: py practice.py")
print()

# ------------------------------------------------------------------
# Task 1: Numbers
# Make answer_1 equal 12 using a math expression (not just typing 12).
# Hint: * multiplies. Try 3 * 4.
# ------------------------------------------------------------------
answer_1 = 0  # TODO: replace 0 with an expression that equals 12
score += check(1, "Numbers", answer_1, 12)

# ------------------------------------------------------------------
# Task 2: Strings
# Build answer_2 from the variable below so it says: Hello, Sam!
# Hint: an f-string looks like f"Hello, {name}!"
# ------------------------------------------------------------------
name = "Sam"
answer_2 = ""  # TODO: use an f-string with {name}
score += check(2, "Strings", answer_2, "Hello, Sam!")

# ------------------------------------------------------------------
# Task 3: Lists
# Add "cherry" to the end of the fruits list.
# Hint: fruits.append("something")
# ------------------------------------------------------------------
fruits = ["apple", "banana"]
# TODO: add "cherry" to fruits on the line below

score += check(3, "Lists", fruits, ["apple", "banana", "cherry"])

# ------------------------------------------------------------------
# Task 4: Loops
# Add every number in [1, 2, 3, 4] to total, one by one, using a for loop.
# Expected total: 1 + 2 + 3 + 4 = 10
# Hint: inside the loop, write: total = total + number
# ------------------------------------------------------------------
total_so_far = 0
# TODO: write a for loop that adds each number in [1, 2, 3, 4] to total_so_far

score += check(4, "Loops", total_so_far, 10)

# ------------------------------------------------------------------
# Task 5: Functions
# Finish double() so it returns the number multiplied by 2.
# Hint: return number * 2
# ------------------------------------------------------------------
def double(number):
    # TODO: replace pass with a return line
    pass


score += check(5, "Functions", double(6), 12)

print()
print(f"Score: {score}/{total}")
if score == total:
    print("All done! Try changing the lesson or making your own puzzle.")
else:
    print("Fix one thing at a time, save, and run again.")
