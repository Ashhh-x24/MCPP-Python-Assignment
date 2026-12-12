"""Q3: Main program that imports and uses the mymath module."""

import mymath


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main():
    while True:
        print("\n===== MATH TOOLS (using mymath module) =====")
        print("1 - Factorial")
        print("2 - Check Prime")
        print("3 - Reverse a Number")
        print("4 - Check Palindrome")
        print("5 - Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break
        elif choice == "1":
            n = read_int("Enter a number: ")
            result = mymath.factorial(n)
            if result is None:
                print("Factorial is not defined for negative numbers.")
            else:
                print(f"Factorial of {n} = {result}")
        elif choice == "2":
            n = read_int("Enter a number: ")
            if mymath.is_prime(n):
                print(f"{n} is a prime number.")
            else:
                print(f"{n} is not a prime number.")
        elif choice == "3":
            n = read_int("Enter a number: ")
            print(f"Reverse of {n} = {mymath.reverse_number(n)}")
        elif choice == "4":
            n = read_int("Enter a number: ")
            if mymath.is_palindrome(n):
                print(f"{n} is a palindrome.")
            else:
                print(f"{n} is not a palindrome.")
        else:
            print("Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    main()
