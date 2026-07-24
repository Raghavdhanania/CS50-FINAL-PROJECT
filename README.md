# Scientific Calculator
# YOUTUBE VIDEO URL : https://youtu.be/oDU6QQW_TBw

## Overview

This is a scientific calculator built in Python that performs all your basic arithmetic operations along with advanced mathematical functions. It's a menu-driven calculator where you pick what operation you want to do, enter your numbers, and it gives you the result instantly. No complicated syntax needed—just select from the menu and go.

## Features

The calculator can do the following:

**Basic Operations:**
- Addition
- Subtraction
- Multiplication
- Division (with error handling for zero division)

**Trigonometric Functions:**
- Sine (accepts degrees, automatically converts to radians)
- Cosine (accepts degrees, automatically converts to radians)
- Tangent (accepts degrees, automatically converts to radians)
- Degrees to Radians conversion

**Other Mathematical Operations:**
- Square Root (with error handling for negative numbers)
- Power/Exponent (raise any number to a power)
- Natural Logarithm (base e)
- Logarithm Base 10

All results are automatically rounded to 2 decimal places for easy reading. The calculator validates all inputs before calculating, so if you make a mistake, it tells you to try again instead of crashing.

## Project Structure

```
scientific_calculator/
├── project.py           # Main program - contains all math functions and the orchestrator
├── ui.py               # User interface - handles all menus and displays
├── validation.py       # Input validation - checks if inputs are valid numbers
├── test_project.py     # Automated tests using pytest
├── requirements.txt    # List of dependencies (just pytest)
└── README.md          # This file
```

### File Breakdown

**project.py** - This is where all the action happens. It has the `main()` function that runs the calculator in a loop. It also contains 12 math functions (add, subtract, multiply, divide, sine, cosine, tangent, deg_to_rad, sqrt, power, ln, log10). These functions take numbers in, do the calculation, and return the result. If something goes wrong (like dividing by zero), the function raises an error that gets caught and shown to the user.

**ui.py** - This handles everything the user sees and interacts with. It displays the menu, asks for your choice, asks for the numbers you want to calculate with, and shows the final result. It also handles empty input by asking you to try again.

**validation.py** - This checks if the things you enter are actually valid. It has two functions: one that checks if your menu choice is between 1-13, and another that checks if the numbers you enter are actual numbers (not random text).

**test_project.py** - These are automated tests that make sure the calculator works correctly. It tests basic operations, error handling (like division by zero), and edge cases. You can run these to make sure nothing is broken.

## Setup and Installation

**Step 1: Clone or download the project**

Get all the files into a folder called `scientific_calculator`.

**Step 2: Install dependencies**

The only external dependency is pytest (for testing). Install it with:

```bash
pip install -r requirements.txt
```

Or just install pytest directly:

```bash
pip install pytest
```

That's it! Python's built-in `math` module handles all the calculations, so you don't need anything else.

## How to Run

**To start the calculator:**

```bash
python project.py
```

The calculator will display a menu with all 13 options (12 operations + exit).

### Command Line Arguments

This is a menu-driven calculator, so there are no command line arguments. Everything happens through the interactive menu inside the program.

## How to Use the Calculator

**Step 1: Run the program**
```bash
python project.py
```

**Step 2: View the menu**

You'll see something like:
```
========== SCIENTIFIC CALCULATOR ==========
BASIC OPERATIONS:>>
  1. Addition
  2. Subtraction
  ...
  13. Exit
ENTER YOUR CHOICE [1-13]:>>
```

**Step 3: Enter your choice**

Type a number from 1-13 and press Enter. Let's say you want to add two numbers.

**Step 4: Enter your numbers**

For addition, it asks:
```
ENTER first number: 5
ENTER second number: 3
RESULT: 8.0
```

**Step 5: Continue or exit**

After seeing the result, the menu appears again. You can do another calculation or type 13 to exit.

### Example Operations

**Addition:** Choice 1 → enter 10 and 5 → Result: 15.0

**Sine of 45 degrees:** Choice 5 → enter 45 → Result: 0.71 (approximately)

**Square root of 16:** Choice 9 → enter 16 → Result: 4.0

**Log base 10 of 100:** Choice 12 → enter 100 → Result: 2.0

**Power (2 to the 5th):** Choice 10 → enter 2 as base, 5 as exponent → Result: 32.0

## How to Test

**Run the automated tests:**

```bash
pytest test_project.py -v
```

The `-v` flag shows you what each test is doing. You should see something like:

```
test_project.py::test_add PASSED
test_project.py::test_divide PASSED
test_project.py::test_divide_by_zero PASSED
...
```

If all tests pass (show PASSED), then your calculator is working correctly.

## Design Choices

**Menu-Driven Interface:** I chose a simple menu system because it's straightforward and doesn't require learning complicated commands. Just pick a number and follow the prompts.

**Automatic Degree to Radian Conversion:** For trigonometric functions, the calculator accepts input in degrees (which most people think in) but automatically converts to radians internally. This makes it more user-friendly than requiring users to manually convert.

**Input Validation:** All inputs are validated before calculations happen. If you type invalid data (like letters when numbers are expected), the calculator tells you and asks you to try again. If you press Enter without typing anything, it also catches that and asks again.

**Error Handling with Exceptions:** When math operations fail (like dividing by zero or taking the square root of a negative), the functions raise exceptions. The main program catches these and shows a friendly error message instead of crashing.

**Modular Code Structure:** The code is split into separate files based on what they do (math operations, user interface, validation). This makes the code easier to test and maintain.

**Rounding to 2 Decimals:** All results are rounded to 2 decimal places to keep them readable. This is standard for calculators.

## Limitations and Future Improvements

**Current Limitations:**
- The calculator can only do one operation at a time (no chaining like "5 + 3 * 2")
- No memory functions to store previous results
- No calculation history to see what you calculated before
- Trigonometric functions only work in degrees (though you can use the Degrees to Radians option if needed)

**Possible Future Features:**
- Add memory functions (M+, M-, MR) to store numbers
- Show calculation history so users can see their past operations
- Support for more functions (inverse trig functions, hyperbolic functions, etc.)
- Ability to chain operations together
- Save results to a file

## Academic Integrity

This project was created for CS50P (Harvard's Introduction to Programming with Python course). All code was written by me following the course guidelines and design principles taught throughout the course.

## Questions or Issues?

If something doesn't work as expected, make sure:
1. Python is installed (version 3.6 or higher)
2. pytest is installed (`pip install pytest`)
3. All files are in the same folder
4. You're running `python project.py` from the correct directory

Good luck using the calculator!
