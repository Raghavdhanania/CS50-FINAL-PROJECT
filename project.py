#Importing all the necessary Files and carrying out the main function

import math
import ui
import validation

def main():
    calculator_status = True

    while calculator_status == True:
        ui.display()

        choice = ui.user_choice()
        if not validation.valid_choice(choice):
            ui.display_error("INVALID CHOICE, ENTER A NUMBER BETWEEN 1-13!")
            continue

        if choice == 13:
            print("**THANKYOU FOR USING THE CALCULATOR**")
            calculator_status = False
            break

        inputs = ui.get_inputs(choice)

        input_floats = []
        invalid_input = False

        for i in inputs:
            if not validation.valid_num(i):
                ui.display_error("Invalid number. Please try again.")
                invalid_input = True
                break

        if invalid_input:
            continue

        for i in inputs:
            input_floats.append(float(i))

        try:
            if choice == 1:
                result = add(input_floats[0], input_floats[1])
            elif choice == 2:
                result = subtract(input_floats[0], input_floats[1])
            elif choice == 3:
                result = multiply(input_floats[0], input_floats[1])
            elif choice == 4:
                result = divide(input_floats[0], input_floats[1])
            elif choice == 5:
                result = sine(input_floats[0])
            elif choice == 6:
                result = cosine(input_floats[0])
            elif choice == 7:
                result = tan(input_floats[0])
            elif choice == 8:
                result = deg_to_rad(input_floats[0])
            elif choice == 9:
                result = sqrt(input_floats[0])
            elif choice == 10:
                result = power(input_floats[0], input_floats[1])
            elif choice == 11:
                result = ln(input_floats[0])
            elif choice == 12:
                result = log10(input_floats[0])

        except ValueError as error:
            ui.display_error(str(error))
            continue

        ui.display_result(result)



def add(a, b):
    return float(a + b)


def subtract(a, b):
    return float(a - b)


def multiply(a, b):
    return float(a * b)


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return float(a / b)


def sine(angle_degrees):
    angle_radians = math.radians(angle_degrees)
    return float(math.sin(angle_radians))


def cosine(angle_degrees):
    angle_radians = math.radians(angle_degrees)
    return float(math.cos(angle_radians))


def tan(angle_degrees):
    angle_radians = math.radians(angle_degrees)
    return float(math.tan(angle_radians))


def deg_to_rad(degrees):
    return float(math.radians(degrees))


def sqrt(n):
    if n < 0:
        raise ValueError("Cannot find the square root of a negative number")
    return float(math.sqrt(n))


def power(base, exp):
    return float(math.pow(base, exp))


def ln(n):
    if n <= 0:
        raise ValueError("Cannot find natural log of zero or negative numbers")
    return float(math.log(n))


def log10(n):
    if n <= 0:
        raise ValueError("Cannot find logarithm of zero or negative numbers")
    return float(math.log10(n))


if __name__ == "__main__":
    main()
