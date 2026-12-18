# ===============================================================
# Name        : Shivam Kumar
# Roll Number : RU-25-11678
# Section     : 3A
# Unit        : 2
# Question No : 2.3
# Title       : Fault-Tolerant Scientific Calculator & Logger
# ===============================================================
"""Scientific calculator built on the math module, with try-except-else-finally,
a custom NegativeSqrtError and an in-memory calculation history."""

import math
from datetime import datetime


class NegativeSqrtError(Exception):
    """Raised when the square root of a negative number is requested."""

    def __init__(self, value):
        super().__init__(f"Square root of a negative number ({value}) is not real.")
        self.value = value


# ---------------- calculator functions ----------------
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b  # raises ZeroDivisionError when b == 0


def power(a, b):
    return math.pow(a, b)  # may raise OverflowError / ValueError


def square_root(a):
    if a < 0:
        raise NegativeSqrtError(a)
    return math.sqrt(a)


def natural_log(a):
    return math.log(a)  # ValueError for a <= 0


def log_base(a, base):
    return math.log(a, base)  # ValueError / ZeroDivisionError (base 1)


def sine(deg):
    return math.sin(math.radians(deg))


def cosine(deg):
    return math.cos(math.radians(deg))


def tangent(deg):
    if math.isclose(math.cos(math.radians(deg)), 0, abs_tol=1e-12):
        raise ValueError(f"tan({deg}) is undefined.")
    return math.tan(math.radians(deg))


# name, function, number of inputs, prompt labels
OPERATIONS = {
    "1": ("Add", add, ["First number", "Second number"]),
    "2": ("Subtract", subtract, ["First number", "Second number"]),
    "3": ("Multiply", multiply, ["First number", "Second number"]),
    "4": ("Divide", divide, ["Dividend", "Divisor"]),
    "5": ("Power (a^b)", power, ["Base", "Exponent"]),
    "6": ("Square root", square_root, ["Number"]),
    "7": ("Natural log (ln)", natural_log, ["Number"]),
    "8": ("Log (custom base)", log_base, ["Number", "Base"]),
    "9": ("sin (degrees)", sine, ["Angle in degrees"]),
    "10": ("cos (degrees)", cosine, ["Angle in degrees"]),
    "11": ("tan (degrees)", tangent, ["Angle in degrees"]),
}


def show_menu():
    print("\n===== SCIENTIFIC CALCULATOR =====")
    for key, (name, _, _) in OPERATIONS.items():
        print(f"{key:>3}. {name}")
    print(" 12. View history")
    print("  0. Exit")


def show_history(history):
    if not history:
        print("  History is empty.")
        return
    print("\n--- Calculation History ---")
    for i, entry in enumerate(history, 1):
        print(f"{i:>2}. [{entry['time']}] {entry['expr']} = {entry['result']}")


def main():
    history = []
    attempts = 0
    print("Scientific Calculator (math module)")
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print(f"Exiting. Total successful calculations stored: {len(history)}")
            break
        if choice == "12":
            show_history(history)
            continue
        if choice not in OPERATIONS:
            print("  [!] Invalid option.")
            continue

        name, func, labels = OPERATIONS[choice]
        attempts += 1
        status = "FAILED"
        try:
            args = [float(input(f"  {label}: ")) for label in labels]
            result = func(*args)
        except NegativeSqrtError as err:
            print(f"  [Math Error] {err}")
        except ZeroDivisionError:
            print("  [Math Error] Division by zero is not allowed.")
        except OverflowError:
            print("  [Math Error] Result is too large to represent (overflow).")
        except ValueError as err:
            print(f"  [Input/Domain Error] {err}")
        else:
            shown = format(result, ".10g")
            print(f"  Result: {shown}")
            expr = f"{name}({', '.join(format(a, 'g') for a in args)})"
            history.append({"time": datetime.now().strftime("%H:%M:%S"), "expr": expr, "result": shown})
            status = "SUCCESS"
        finally:
            print(f"  [AUDIT] Attempt #{attempts} | operation={name} | status={status} | "
                  f"history entries={len(history)}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Goodbye!")
