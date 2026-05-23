class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):
        print(f"\nEmployee ID : {self.emp_id}")
        print(f"Name        : {self.name}")
        print(f"Department  : {self.department}")
        print(f"Salary      : {self.salary}")
        print("-" * 30)


def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    salary = input("Enter Salary: ")

    with open("employees.txt", "a") as file:
        file.write(f"{emp_id},{name},{department},{salary}\n")

    print("\nEmployee Added Successfully")


def view_employees():
    try:
        with open("employees.txt", "r") as file:
            data = file.readlines()

            if not data:
                print("\nNo employee records found")
                return

            print("\n===== Employee Records =====")

            for line in data:
                emp_id, name, department, salary = line.strip().split(",")

                employee = Employee(emp_id, name, department, salary)
                employee.display()

    except FileNotFoundError:
        print("\nEmployee file not found")


def search_employee():
    search_id = input("Enter Employee ID to Search: ")

    found = False

    try:
        with open("employees.txt", "r") as file:
            data = file.readlines()

            for line in data:
                emp_id, name, department, salary = line.strip().split(",")

                if emp_id == search_id:
                    employee = Employee(emp_id, name, department, salary)

                    print("\nEmployee Found")
                    employee.display()

                    found = True
                    break

            if not found:
                print("\nEmployee Not Found")

    except FileNotFoundError:
        print("\nEmployee file not found")


def delete_employee():
    delete_id = input("Enter Employee ID to Delete: ")

    found = False

    try:
        with open("employees.txt", "r") as file:
            data = file.readlines()

        with open("employees.txt", "w") as file:
            for line in data:
                emp_id, name, department, salary = line.strip().split(",")

                if emp_id != delete_id:
                    file.write(line)
                else:
                    found = True

        if found:
            print("\nEmployee Deleted Successfully")
        else:
            print("\nEmployee Not Found")

    except FileNotFoundError:
        print("\nEmployee file not found")


while True:
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_employees()

    elif choice == "3":
        search_employee()

    elif choice == "4":
        delete_employee()

    elif choice == "5":
        print("\nThank You!")
        break

    else:
        print("\nInvalid Choice")