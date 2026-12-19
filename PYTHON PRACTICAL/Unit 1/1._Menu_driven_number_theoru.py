# Menu-Driven Number Theory & Pattern Suite

while True:

    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Verification")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # Option 1: Prime Check and Prime Factors
    if choice == 1:

        n = int(input("Enter a number: "))

        if n <= 1:
            print("Not a Prime Number")
            print("No prime factors available")

        else:
            is_prime = True

            # Prime number check using for loop
            for i in range(2, n):
                if n % i == 0:
                    is_prime = False
                    break

            if is_prime:
                print(n, "is a Prime Number")
            else:
                print(n, "is not a Prime Number")

            # Prime factor calculation using while loop
            num = n
            i = 2

            print("Prime Factors:", end=" ")

            while i <= num:
                if num % i == 0:
                    print(i, end=" ")
                    num = num // i
                else:
                    i += 1

            print()

    # Option 2: Armstrong and Palindrome
    elif choice == 2:

        n = int(input("Enter a number: "))

        if n < 0:
            print("Enter a non-negative number")

        else:
            # Armstrong number check
            temp = n
            digits = len(str(n))
            total = 0

            while temp > 0:
                digit = temp % 10
                total = total + digit ** digits
                temp = temp // 10

            if total == n:
                print(n, "is an Armstrong Number")
            else:
                print(n, "is not an Armstrong Number")

            # Palindrome number check
            original = n
            reverse = 0

            while n > 0:
                digit = n % 10
                reverse = reverse * 10 + digit
                n = n // 10

            if original == reverse:
                print(original, "is a Palindrome")
            else:
                print(original, "is not a Palindrome")

    # Option 3: GCD and LCM
    elif choice == 3:

        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        if a == 0 and b == 0:
            print("GCD and LCM are undefined")

        else:
            x = abs(a)
            y = abs(b)

            # GCD using Euclidean algorithm
            while y != 0:
                remainder = x % y
                x = y
                y = remainder

            gcd = x

            # LCM calculation
            if a == 0 or b == 0:
                lcm = 0
            else:
                lcm = abs(a * b) // gcd

            print("GCD =", gcd)
            print("LCM =", lcm)

    # Option 4: Numeric Pyramid Pattern
    elif choice == 4:

        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter a positive number")

        else:
            for i in range(1, rows + 1):

                for j in range(1, i + 1):
                    print(j, end=" ")

                print()

    # Option 5: Placeholder
    elif choice == 5:

        pass

    # Option 6: Exit
    elif choice == 6:

        print("Program Exited Successfully!")
        break

    # Invalid choice
    else:

        print("Invalid Choice! Please Try Again.")
        continue
