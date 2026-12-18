# Name: Abhijeet | Roll No: 10040 | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit
operation_count = 0      # global scope tracker

def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

def list_sum(lst):
    return 0 if not lst else lst[0] + list_sum(lst[1:])

def binary_search(lst, target, lo=0, hi=None):
    hi = len(lst) - 1 if hi is None else hi
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, hi)
    return binary_search(lst, target, lo, mid - 1)

def greet(name, greeting="Hello", punctuation="!"):    # default arguments
    return f"{greeting}, {name}{punctuation}"

def scope_demo():
    global operation_count
    local_var = "I exist only inside scope_demo()"
    operation_count += 1
    print(local_var, "| global operation_count =", operation_count)

def read_list():
    return [float(x) for x in input("Enter numbers separated by spaces: ").split()]

def pipeline():
    data = read_list()
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.9, 2), cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    print("Cleaned (no negatives):", cleaned)
    print("Evens                :", evens)
    print("10% discounted       :", discounted)
    print("Squared              :", squared)

while True:
    print("\n1. Recursion  2. Arguments & scope  3. Data pipeline  0. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        n = int(input("n (small integer): "))
        print("Fibonacci series:", [fibonacci(i) for i in range(n)])
        print("Factorial:", factorial(n))
        lst = sorted(read_list())
        print("Recursive sum:", list_sum(lst))
        t = float(input("Search value: "))
        print("Binary search index:", binary_search(lst, t))
        operation_count += 1
    elif ch == "2":
        print(greet("Asha"))
        print(greet("Ravi", punctuation="."))
        print(greet(greeting="Namaste", name="Meena"))   # keyword arguments
        scope_demo()
    elif ch == "3":
        pipeline()
        operation_count += 1
    elif ch == "0":
        print("Total operations executed:", operation_count)
        break
    else:
        print("Invalid choice.")
