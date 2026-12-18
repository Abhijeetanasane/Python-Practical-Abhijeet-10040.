# Name: Abhijeet | Roll No: 10040 | Unit: 3 | Question: 3.2
# University Employee & Payroll System
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<10}{type(self).__name__:<18}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra, da = 0.20 * self.base_salary, 0.10 * self.base_salary
        return self.base_salary + hra + da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance / 100)

staff = [
    FullTimeEmployee(101, "Anita", "CS", 60000, bonus=5000),
    FullTimeEmployee(102, "Rahul", "Maths", 55000, bonus=3000),
    PartTimeEmployee(201, "Sneha", "Physics", 500, 80),
    PartTimeEmployee(202, "Karan", "CS", 450, 60),
    Intern(301, "Divya", "CS", 12000, 92),
    Intern(302, "Imran", "Maths", 10000, 85),
]

print("MONTHLY PAYROLL REPORT")
print(f"{'ID':<6}{'Name':<12}{'Dept':<10}{'Type':<18}{'Salary':>10}")
total = 0
for e in staff:                      # polymorphic call
    sal = e.calculate_salary()
    total += sal
    print(e.display_info() + f"{sal:>10,.2f}")
print("-" * 56)
print(f"{'Total expenditure':<46}{total:>10,.2f}")
