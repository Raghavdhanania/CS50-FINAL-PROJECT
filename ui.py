

#UI OF EVERYTHING THAT THE USER SEES


def display():
    print("""========== SCIENTIFIC CALCULATOR ==========
BASIC OPERATIONS:>>
  1. Addition
  2. Subtraction
  3. Multiplication
  4. Division

TRIGONOMETRIC FUNCTIONS:>>
  5. Sine
  6. Cosine
  7. Tangent
  8. Degrees to Radians

OTHER OPERATIONS:>>
  9. Square Root
  10. Power
  11. Natural Log
  12. Log Base 10

  13. Exit""")


def user_choice():
    while True:
        try:
            choice = int(input("ENTER YOUR CHOICE [1-13]:>> "))
            return choice
        except ValueError:
            print("Invalid input. Please enter a number between 1-13.")


def one_number(a):
    while True:
        value = input(f"ENTER {a}: ")
        if value.strip() == "":
            print("Input cannot be empty. Please try again.")
            continue
        return [value]  


def two_numbers(a, b):
    while True:
        num1 = input(f"ENTER {a}: ")
        if num1.strip() == "":
            print("Input cannot be empty. Please try again.")
            continue

        num2 = input(f"ENTER {b}: ")
        if num2.strip() == "":
            print("Input cannot be empty. Please try again.")
            continue

        return [num1, num2]

def get_inputs(choice):

    if choice in [1,2,3,4]:
        return two_numbers("first number","second number")

    elif choice in [5,6,7,8,9,11,12]:
        return one_number("number")

    elif choice==10:
        return two_numbers("base","exponent")


def display_result(result):
    print("RESULT:",round(result,2))


def display_error(message):
    print(f"Error: {message}")
    print("Please try again.")

