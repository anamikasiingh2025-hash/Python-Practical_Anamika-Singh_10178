
# Fault-Tolerant Scientific Calculator and Logger

import math
import logging

# Configure Logger
logging.basicConfig(
    filename="calculator.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Addition
def addition(a, b):
    return a + b


# Subtraction
def subtraction(a, b):
    return a - b


# Multiplication
def multiplication(a, b):
    return a * b


# Division with Error Handling
def division(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed!")
    return a / b


# Square Root
def square_root(a):
    if a < 0:
        raise ValueError("Square root of negative number is not allowed!")
    return math.sqrt(a)


# Power
def power(a, b):
    return a ** b


# Logarithm
def logarithm(a):
    if a <= 0:
        raise ValueError("Logarithm requires a positive number!")
    return math.log10(a)


# Main Calculator
while True:

    print("\n===== FAULT-TOLERANT SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Square Root")
    print("6. Power")
    print("7. Logarithm")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "8":
        print("Calculator Closed Successfully!")
        logging.info("Calculator closed")
        break

    try:
        if choice == "5" or choice == "7":
            a = float(input("Enter a number: "))
        elif choice in ["1", "2", "3", "4", "6"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        else:
            print("Invalid Choice!")
            logging.warning("Invalid menu choice")
            continue

        if choice == "1":
            result = addition(a, b)

        elif choice == "2":
            result = subtraction(a, b)

        elif choice == "3":
            result = multiplication(a, b)

        elif choice == "4":
            result = division(a, b)

        elif choice == "5":
            result = square_root(a)

        elif choice == "6":
            result = power(a, b)

        elif choice == "7":
            result = logarithm(a)

        print("Result:", result)
        logging.info("Operation successful. Result: %s", result)

    except ValueError as error:
        print("Input Error:", error)
        logging.error("Value Error: %s", error)

    except ZeroDivisionError as error:
        print("Math Error:", error)
        logging.error("Zero Division Error: %s", error)

    except OverflowError as error:
        print("Calculation Overflow:", error)
        logging.error("Overflow Error: %s", error)

    except Exception as error:
        print("Unexpected Error:", error)
        logging.exception("Unexpected error occurred")
