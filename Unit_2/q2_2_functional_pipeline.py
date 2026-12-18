# ===============================================================
# Name        : Shivam Kumar
# Roll Number : RU-25-11678
# Section     : 3A
# Unit        : 2
# Question No : 2.2
# Title       : Functional Data Pipeline & Recursive Toolkit
# ===============================================================
"""Menu-driven utility: (a) recursion, (b) default/keyword arguments and
local vs global scope, (c) lambda / filter / map data pipeline."""

total_operations = 0  # global counter of operations performed


def track(label):
    """Increase the GLOBAL counter (needs the `global` keyword)."""
    global total_operations
    total_operations += 1
    print(f"  [tracker] '{label}' done | total operations so far = {total_operations}")


# ---------------- (a) recursion ----------------
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(items):
    if not items:
        return 0
    return items[0] + list_sum(items[1:])


def binary_search(items, target, low=0, high=None):
    """Recursive binary search on a SORTED list. Returns the index or -1."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search(items, target, mid + 1, high)
    return binary_search(items, target, low, mid - 1)


# ---------------- (b) default / keyword arguments & scope ----------------
def final_price(price, discount=10, tax=5, *, currency="Rs."):
    """discount and tax have default values; currency is keyword-only."""
    discounted = price * (1 - discount / 100)
    total = discounted * (1 + tax / 100)
    return f"{currency} {total:,.2f}"


def scope_demo():
    local_counter = 999                 # local variable, invisible outside this function
    shadow = "local"
    print(f"  Inside function  : local_counter = {local_counter}, "
          f"global total_operations = {total_operations}")

    def inner():
        shadow = "inner-local"          # shadows the enclosing variable
        return shadow

    print(f"  inner() returned '{inner()}', while enclosing shadow is still '{shadow}'")


# ---------------- input helpers ----------------
def read_int(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  [!] Please enter a whole number.")
            continue
        if not minimum <= value <= maximum:
            print(f"  [!] Enter a value between {minimum} and {maximum}.")
            continue
        return value


def read_number_list(prompt, default):
    raw = input(prompt).strip()
    if not raw:
        print(f"  Using sample list: {default}")
        return list(default)
    try:
        return [float(x) if "." in x else int(x) for x in raw.replace(",", " ").split()]
    except ValueError:
        print(f"  [!] Invalid list - using sample: {default}")
        return list(default)


# ---------------- menu options ----------------
def option_recursion():
    n = read_int("  n for Fibonacci / factorial (0-25): ", 0, 25)
    print(f"  fibonacci({n}) = {fibonacci(n)}")
    print(f"  factorial({n}) = {factorial(n)}")
    items = read_number_list("  Numbers (space/comma separated, Enter for sample): ", [42, 7, 19, 3, 88, 25, 61])
    print(f"  list_sum({items}) = {list_sum(items)}")
    ordered = sorted(items)
    target = read_int("  Search target (integer): ", -10**9, 10**9)
    index = binary_search(ordered, target)
    print(f"  Sorted list: {ordered}")
    print(f"  binary_search for {target}: " + (f"found at index {index}" if index != -1 else "not found"))
    track("recursion toolkit")


def option_arguments():
    try:
        price = float(input("  Enter item price: "))
    except ValueError:
        print("  [!] Invalid price.")
        return
    print("  final_price(price)                         ->", final_price(price))
    print("  final_price(price, 20)                     ->", final_price(price, 20))
    print("  final_price(price, tax=18)                 ->", final_price(price, tax=18))
    print("  final_price(price=price, discount=25, tax=12, currency='INR') ->",
          final_price(price=price, discount=25, tax=12, currency="INR"))
    track("default/keyword arguments")


def option_scope():
    scope_demo()
    track("scope demo")


def option_pipeline():
    sample = [12, -7, 5, 18, -3, 24, 9, 30, -15, 16, 7, 40]
    data = read_number_list("  Numbers (space/comma separated, Enter for sample): ", sample)
    discount = read_int("  Discount percent for the price map (0-90): ", 0, 90)

    cleaned = list(filter(lambda x: x >= 0, data))                       # remove negatives
    evens = list(filter(lambda x: x % 2 == 0, cleaned))                  # keep evens
    discounted = list(map(lambda p: round(p * (1 - discount / 100), 2), cleaned))
    squared = list(map(lambda x: x ** 2, evens))

    print(f"  Original            : {data}")
    print(f"  Negatives removed   : {cleaned}")
    print(f"  Even values         : {evens}")
    print(f"  Discounted ({discount}%)   : {discounted}")
    print(f"  Squares of evens    : {squared}")
    track("lambda/filter/map pipeline")


def main():
    actions = {"1": option_recursion, "2": option_arguments, "3": option_scope, "4": option_pipeline}
    while True:
        print("\n===== FUNCTIONAL PIPELINE & RECURSIVE TOOLKIT =====")
        print(" 1. Recursion: Fibonacci, factorial, list sum, binary search")
        print(" 2. Default & keyword arguments (price calculator)")
        print(" 3. Local vs global scope demo")
        print(" 4. Lambda + filter + map pipeline")
        print(" 0. Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            print(f"Exiting. Total operations performed: {total_operations}")
            break
        if choice in actions:
            actions[choice]()
        else:
            print("  [!] Invalid choice.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Goodbye!")
