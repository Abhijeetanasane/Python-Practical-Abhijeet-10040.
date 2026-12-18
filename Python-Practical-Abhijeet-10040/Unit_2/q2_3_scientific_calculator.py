# Name: Abhijeet | Roll No: 10040 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []
errors = 0

def sqrt(x):
    if x < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number")
    return math.sqrt(x)

# lambda-based operation table: name -> (function, number of operands)
OPS = {
    "add": (lambda a, b: a + b, 2),
    "sub": (lambda a, b: a - b, 2),
    "mul": (lambda a, b: a * b, 2),
    "div": (lambda a, b: a / b, 2),
    "pow": (lambda a, b: math.pow(a, b), 2),
    "sqrt": (sqrt, 1),
    "log": (lambda a: math.log(a), 1),
    "sin": (lambda a: math.sin(math.radians(a)), 1),
    "cos": (lambda a: math.cos(math.radians(a)), 1),
    "tan": (lambda a: math.tan(math.radians(a)), 1),
}

print("Operations:", ", ".join(OPS), "| 'history' to view log | 'quit' to exit")
while True:
    op = input("\nOperation: ").strip().lower()
    if op == "quit":
        break
    if op == "history":
        for i, h in enumerate(history, 1):
            print(f"  {i}. {h}")
        continue
    if op not in OPS:
        print("Unknown operation.")
        continue
    func, arity = OPS[op]
    try:
        args = [float(input(f"  Operand {i + 1}: ")) for i in range(arity)]
        result = func(*args)
    except ZeroDivisionError:
        errors += 1
        print("Error: division by zero.")
    except ValueError:
        errors += 1
        print("Error: invalid number or math domain error (e.g. log of <= 0).")
    except OverflowError:
        errors += 1
        print("Error: result too large.")
    except NegativeSqrtError as e:
        errors += 1
        print("Error:", e)
    else:
        history.append(f"{op}{tuple(args)} = {result}")
        print("Result:", result)
    finally:
        print(f"[audit] valid={len(history)} errors={errors}")
