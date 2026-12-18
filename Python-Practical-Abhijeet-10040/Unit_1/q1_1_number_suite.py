# Name: Abhijeet | Roll No: 10040 | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite
import math

def get_positive_int(prompt):
    """Read a positive integer with explicit type casting and validation."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("  Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("  Invalid input, enter a whole number.")

def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_prime(n):
    return n > 1 and all(n % i for i in range(2, int(math.sqrt(n)) + 1))

def option_a():
    n = get_positive_int("Enter a number: ")
    print("Prime factors:", prime_factors(n))
    print(n, "is prime" if is_prime(n) else "is not prime")

def option_b():
    n = get_positive_int("Enter a number: ")
    digits = str(n)
    power = len(digits)
    arm = sum(int(d) ** power for d in digits) == n
    print(n, "is an Armstrong number" if arm else "is not an Armstrong number")
    print(n, "is a Palindrome" if digits == digits[::-1] else "is not a Palindrome")

def option_c():
    a = get_positive_int("First number: ")
    b = get_positive_int("Second number: ")
    x, y = a, b
    while y:
        x, y = y, x % y          # Euclid using % operator
    print("GCD =", x, "| LCM =", (a * b) // x)

def option_d():
    rows = get_positive_int("Number of rows: ")
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

while True:
    print("\n1. Prime factors & prime check\n2. Armstrong & Palindrome\n"
          "3. GCD / LCM\n4. Numeric pyramid\n5. Future option\n0. Exit")
    choice = input("Choice: ").strip()
    if choice not in {"0", "1", "2", "3", "4", "5"}:
        print("Invalid choice, try again.")
        continue                  # re-prompt
    if choice == "0":
        print("Goodbye!")
        break                     # exit
    elif choice == "1":
        option_a()
    elif choice == "2":
        option_b()
    elif choice == "3":
        option_c()
    elif choice == "4":
        option_d()
    else:
        pass                      # placeholder for a future option
