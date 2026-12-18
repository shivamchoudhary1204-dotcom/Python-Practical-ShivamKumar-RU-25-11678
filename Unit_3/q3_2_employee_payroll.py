# ===============================================================
# Name        : Shivam Kumar
# Roll Number : RU-25-11678
# Section     : 3A
# Unit        : 3
# Question No : 3.2
# Title       : University Employee & Payroll System
# ===============================================================
"""Base class Employee with FullTimeEmployee, PartTimeEmployee and Intern subclasses.
Mixed objects are stored in one list and processed polymorphically."""


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return type(self).__name__

    def details(self):
        return "-"

    def display_info(self):
        print(f"[{self.emp_id}] {self.name} | {self.department} | {self.role()} | "
              f"Monthly pay: Rs. {self.calculate_salary():,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_percent=20, da_percent=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_percent = hra_percent
        self.da_percent = da_percent
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_percent / 100
        da = self.base_salary * self.da_percent / 100
        return self.base_salary + hra + da + self.bonus

    def details(self):
        return f"HRA {self.hra_percent}%, DA {self.da_percent}%, bonus {self.bonus:,.0f}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, base_salary=0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def details(self):
        return f"{self.hours_worked} hrs @ Rs. {self.hourly_rate}"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, base_salary=stipend)
        self.attendance_percent = attendance_percent

    def attendance_factor(self):
        return max(0.0, min(self.attendance_percent, 100)) / 100

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor()

    def details(self):
        return f"stipend {self.base_salary:,.0f}, attendance {self.attendance_percent}%"


def print_payroll(employees):
    line = "=" * 108
    print(line)
    print("MONTHLY PAYROLL REPORT".center(108))
    print(line)
    print(f"{'ID':<7}{'Name':<18}{'Department':<13}{'Role':<18}{'Details':<34}{'Salary (Rs.)':>16}")
    print("-" * 108)
    total = 0.0
    by_role = {}
    for emp in employees:           # polymorphic call: calculate_salary()
        salary = emp.calculate_salary()
        total += salary
        by_role[emp.role()] = by_role.get(emp.role(), 0.0) + salary
        print(f"{emp.emp_id:<7}{emp.name:<18}{emp.department:<13}{emp.role():<18}"
              f"{emp.details():<34}{salary:>16,.2f}")
    print("-" * 108)
    for role, amount in by_role.items():
        print(f"{'Subtotal - ' + role:<90}{amount:>18,.2f}")
    print("=" * 108)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<90}{total:>18,.2f}")
    print("=" * 108)


def main():
    employees = [
        FullTimeEmployee("E101", "Rahul Verma", "Engineering", 60000, 20, 10, 5000),
        FullTimeEmployee("E102", "Priya Singh", "HR", 45000, 18, 8, 2500),
        FullTimeEmployee("E103", "Amit Kumar", "Finance", 52000, 20, 10, 0),
        PartTimeEmployee("P201", "Neha Gupta", "Design", 450, 80),
        PartTimeEmployee("P202", "Sourav Das", "Support", 300, 96),
        Intern("I301", "Ankit Raj", "Engineering", 15000, 92),
        Intern("I302", "Sana Khan", "Marketing", 12000, 78),
    ]
    print("--- Individual employee info (polymorphic display_info) ---")
    for emp in employees:
        emp.display_info()
    print()
    print_payroll(employees)


if __name__ == "__main__":
    main()
