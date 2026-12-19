
# Q2.2 Functional Data Pipeline & Recursive Toolkit

total_operations = 0

# Global operation counter
def count_operation():
    global total_operations
    total_operations += 1


# 1. Fibonacci using recursion
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


def display_fibonacci(count=7):
    count_operation()

    if count <= 0:
        print("Enter a positive number.")
        return

    sequence = []

    for i in range(count):
        sequence.append(fibonacci(i))

    print("Fibonacci Sequence:", sequence)


# 2. Factorial using recursion
def factorial(n):
    if n < 0:
        return None
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)


# 3. Recursive list sum
def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


# 4. Recursive binary search
def binary_search(numbers, target, low=0, high=None):

    if high is None:
        high = len(numbers) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if numbers[mid] == target:
        return mid

    elif target < numbers[mid]:
        return binary_search(numbers, target, low, mid-1)

    else:
        return binary_search(numbers, target, mid+1, high)


# 5. Default arguments
def student_details(name, course="Python"):
    count_operation()
    print("Student Name:", name)
    print("Course:", course)


# 6. Keyword arguments
def calculate_bill(price, quantity=1, discount=0):
    count_operation()

    amount = price * quantity
    final_amount = amount - (amount * discount / 100)

    return final_amount


# 7. Local and global scope
def scope_demo():
    local_message = "I am a local variable"

    print(local_message)
    print("Global operations:", total_operations)


# 8. Data transformation using map, filter and lambda
def data_pipeline():

    count_operation()

    values = list(map(
        int,
        input("Enter numbers separated by spaces: ").split()
    ))

    cleaned = list(filter(lambda x: x >= 0, values))

    even_numbers = list(filter(lambda x: x % 2 == 0, cleaned))

    discounted = list(map(lambda x: x * 0.90, cleaned))

    squared = list(map(lambda x: x ** 2, cleaned))

    print("Original List:", values)
    print("Cleaned List:", cleaned)
    print("Even Numbers:", even_numbers)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)


# Main Menu
while True:

    print("\n===== FUNCTIONAL DATA PIPELINE =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Transformation Pipeline")
    print("8. Total Operations")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = int(input("Enter number of terms: "))
        display_fibonacci(n)

    elif choice == 2:
        n = int(input("Enter a number: "))
        count_operation()

        result = factorial(n)

        if result is None:
            print("Factorial not defined for negative numbers.")
        else:
            print("Factorial:", result)

    elif choice == 3:
        numbers = list(map(
            int,
            input("Enter list elements: ").split()
        ))

        count_operation()
        print("Sum:", recursive_sum(numbers))

    elif choice == 4:
        numbers = list(map(
            int,
            input("Enter sorted list elements: ").split()
        ))

        target = int(input("Enter element to search: "))
        count_operation()

        result = binary_search(numbers, target)

        if result == -1:
            print("Element not found.")
        else:
            print("Element found at index:", result)

    elif choice == 5:
        name = input("Enter student name: ")

        student_details(name)

        amount = calculate_bill(
            price=500,
            quantity=2,
            discount=10
        )

        print("Bill after discount:", amount)

    elif choice == 6:
        count_operation()
        scope_demo()

    elif choice == 7:
        data_pipeline()

    elif choice == 8:
        print("Total Operations:", total_operations)

    elif choice == 9:
        print("Program exited successfully.")
        print("Total Operations:", total_operations)
        break

    else:
        print("Invalid choice! Try again.")
        continue
