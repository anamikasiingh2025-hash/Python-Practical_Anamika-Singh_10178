
# University Employee and Payroll System
# Inheritance, Method Overriding and Polymorphism


# Base Class
class Employee:

    def __init__(self, name, department, base_salary):
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_details(self):
        print("Name:", self.name)
        print("Department:", self.department)


# Subclass 1: Full Time Employee
class FullTimeEmployee(Employee):

    def __init__(self, name, department, base_salary, hra, da, bonus):
        super().__init__(name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    # Method Overriding
    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


# Subclass 2: Part Time Employee
class PartTimeEmployee(Employee):

    def __init__(self, name, department, hourly_rate, hours_worked):
        super().__init__(name, department, 0)

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    # Method Overriding
    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


# Subclass 3: Intern
class Intern(Employee):

    def __init__(self, name, department, stipend, attendance_factor):
        super().__init__(name, department, 0)

        self.stipend = stipend
        self.attendance_factor = attendance_factor

    # Method Overriding
    def calculate_salary(self):
        return self.stipend * self.attendance_factor


# List to Store Different Employee Objects
employees = []


# Function to Generate Payroll Report
def generate_payroll_report():

    total_expenditure = 0

    print("\n========== MONTHLY PAYROLL REPORT ==========")

    if len(employees) == 0:
        print("No employee records found!")
        return

    for emp in employees:

        salary = emp.calculate_salary()

        print("\nEmployee Name:", emp.name)
        print("Department:", emp.department)
        print("Employee Type:", emp.__class__.__name__)
        print("Monthly Salary:", round(salary, 2))

        total_expenditure += salary

    print("\n--------------------------------------------")
    print("Total Employees:", len(employees))
    print("Total Monthly Expenditure:", round(total_expenditure, 2))
    print("============================================")


# Main Menu
while True:

    print("\n===== UNIVERSITY EMPLOYEE & PAYROLL SYSTEM =====")
    print("1. Add Full Time Employee")
    print("2. Add Part Time Employee")
    print("3. Add Intern")
    print("4. Display Payroll Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Full Time Employee
    if choice == "1":

        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")

        base_salary = float(input("Enter Base Salary: "))
        hra = float(input("Enter HRA: "))
        da = float(input("Enter DA: "))
        bonus = float(input("Enter Bonus: "))

        emp = FullTimeEmployee(
            name, department, base_salary, hra, da, bonus
        )

        employees.append(emp)

        print("Full Time Employee Added Successfully!")

    # Part Time Employee
    elif choice == "2":

        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")

        hourly_rate = float(input("Enter Hourly Rate: "))
        hours_worked = float(input("Enter Hours Worked: "))

        emp = PartTimeEmployee(
            name, department, hourly_rate, hours_worked
        )

        employees.append(emp)

        print("Part Time Employee Added Successfully!")

    # Intern
    elif choice == "3":

        name = input("Enter Intern Name: ")
        department = input("Enter Department: ")

        stipend = float(input("Enter Fixed Stipend: "))
        attendance_factor = float(
            input("Enter Attendance Factor (0 to 1): ")
        )

        if attendance_factor < 0 or attendance_factor > 1:
            print("Attendance factor must be between 0 and 1!")
            continue

        emp = Intern(
            name, department, stipend, attendance_factor
        )

        employees.append(emp)

        print("Intern Added Successfully!")

    # Payroll Report
    elif choice == "4":

        generate_payroll_report()

    # Exit
    elif choice == "5":

        print("Exiting Payroll System...")
        break

    else:

        print("Invalid Choice! Please Try Again.")
