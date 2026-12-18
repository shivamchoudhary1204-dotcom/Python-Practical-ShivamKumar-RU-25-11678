# ===============================================================
# Name        : Shivam Kumar
# Roll Number : RU-25-11678
# Section     : 3A
# Unit        : 1
# Question No : 1.3
# Title       : Immutable Student Gradebook Analytics
# ===============================================================
"""Stores students as nested tuples (roll_no, name, (m1, m2, m3, m4)) and computes
total, percentage, grade, topper, lowest scorer, subject averages, number of
students passing every subject and a ranked tuple sorted by percentage."""

SUBJECTS = ("Maths", "Physics", "Chemistry", "Programming")
PASS_MARK = 40

SAMPLE_STUDENTS = (
    (101, "Aarav Singh", (88, 92, 79, 85)),
    (102, "Diya Sharma", (72, 65, 70, 78)),
    (103, "Rohan Verma", (35, 48, 52, 40)),
    (104, "Sneha Patel", (95, 91, 97, 99)),
    (105, "Karan Yadav", (58, 62, 45, 66)),
)


def read_int(prompt, minimum, maximum):
    """Read an integer in [minimum, maximum] with explicit casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("  [!] Please enter a whole number.")
            continue
        if not minimum <= value <= maximum:
            print(f"  [!] Value must be between {minimum} and {maximum}.")
            continue
        return value


def read_students(n):
    students = ()
    for i in range(1, n + 1):
        print(f"\n--- Student {i} of {n} ---")
        while True:
            roll = read_int("  Roll number (1-999999): ", 1, 999999)
            if any(s[0] == roll for s in students):
                print("  [!] Roll number already used.")
                continue
            break
        name = ""
        while not name:
            name = input("  Name: ").strip()
        marks = tuple(read_int(f"  {subject} marks (0-100): ", 0, 100) for subject in SUBJECTS)
        students += ((roll, name, marks),)  # tuples are immutable: build a new one
    return students


def letter_grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 75:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"


def analyse(students):
    """Return a tuple of (roll, name, marks, total, percentage, grade, passed_all)."""
    return tuple(
        (roll, name, marks, sum(marks), sum(marks) / len(marks), letter_grade(sum(marks) / len(marks)),
         all(m >= PASS_MARK for m in marks))
        for roll, name, marks in students
    )


def print_report(students):
    results = analyse(students)
    n = len(results)
    max_total = 100 * len(SUBJECTS)

    print("\n" + "=" * 86)
    print("STUDENT GRADEBOOK".center(86))
    print("=" * 86)
    header = f"{'Roll':<7}{'Name':<16}" + "".join(f"{s[:5]:>7}" for s in SUBJECTS) + f"{'Total':>8}{'%':>8}{'Grade':>7}"
    print(header)
    print("-" * 86)
    for roll, name, marks, total, pct, grade, _ in results:
        print(f"{roll:<7}{name:<16}" + "".join(f"{m:>7}" for m in marks) + f"{total:>8}{pct:>8.2f}{grade:>7}")

    topper = max(results, key=lambda r: r[4])
    lowest = min(results, key=lambda r: r[4])
    subject_avgs = tuple(sum(col) / n for col in zip(*(s[2] for s in students)))
    passed_all = sum(1 for r in results if r[6])

    print("-" * 86)
    print(f"Class topper   : {topper[1]} (Roll {topper[0]}) - {topper[3]}/{max_total} ({topper[4]:.2f}%)")
    print(f"Lowest scorer  : {lowest[1]} (Roll {lowest[0]}) - {lowest[3]}/{max_total} ({lowest[4]:.2f}%)")
    print("Subject-wise averages:")
    for subject, avg in zip(SUBJECTS, subject_avgs):
        print(f"  {subject:<12}: {avg:6.2f}")
    print(f"Passed all subjects (>= {PASS_MARK} in each): {passed_all} of {n}")

    ranked = tuple(sorted(results, key=lambda r: r[4], reverse=True))
    print("\nRANK LIST (by percentage)")
    print(f"{'Rank':<6}{'Roll':<7}{'Name':<16}{'Total':>7}{'%':>9}{'Grade':>7}")
    for rank, (roll, name, _, total, pct, grade, _) in enumerate(ranked, 1):
        print(f"{rank:<6}{roll:<7}{name:<16}{total:>7}{pct:>9.2f}{grade:>7}")


def main():
    print("Immutable Student Gradebook Analytics")
    raw = input("Number of students (Enter to use 5 sample students): ").strip()
    if not raw:
        students = SAMPLE_STUDENTS
        print("Using sample data.")
    else:
        try:
            n = int(raw)
            if n < 1:
                raise ValueError
        except ValueError:
            print("Invalid count - using sample data.")
            students = SAMPLE_STUDENTS
        else:
            students = read_students(n)
    print_report(students)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Goodbye!")
