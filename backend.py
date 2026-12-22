import json

def save_employees(employees):
    with open("employees.json", "w") as file:
        json.dump(employees, file, indent=4)

    print("Employee records saved successfully")

def load_employees():
    try:
        with open("employees.json", "r") as file:
            employees = json.load(file)
            return employees

    except FileNotFoundError:
        return []

def add_employee(employees, employee_id, name, department, salary):

    for employee in employees:
        if employee["id"] == employee_id:
            print("Employee ID already exists")
            return employees

    new_employee = {
        "id": employee_id,
        "name": name,
        "department": department,
        "salary": salary
    }

    employees.append(new_employee)

    print("Employee added successfully")

    return employees



def view_employees(employees):

    if not employees:
        print("No employees found")
        return

    print("========== EMPLOYEE DETAILS ==========")

    for employee in employees:
        print("Employee ID:", employee["id"])
        print("Name:", employee["name"])
        print("Department:", employee["department"])
        print("Salary:", employee["salary"])
        print("--------------------------------------")


def search_employee(employees, employee_id):

    for employee in employees:
        if employee["id"] == employee_id:
            print("Employee ID:", employee["id"])
            print("Name:", employee["name"])
            print("Department:", employee["department"])
            print("Salary:", employee["salary"])

            return employee

    print("Employee not found")
    return None


def update_employee(employees, employee_id, new_department, new_salary):

    for employee in employees:
        if employee["id"] == employee_id:

            employee["department"] = new_department
            employee["salary"] = new_salary

            print("Employee updated successfully")
            return employees

    print("Employee not found")
    return employees


def delete_employee(employees, employee_id):

    for index, employee in enumerate(employees):

        if employee["id"] == employee_id:
            employees.pop(index)
            print("Employee deleted successfully")
            return employees

    print("Employee not found")
    return employees


employees = load_employees()


while True:
    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        employee_id = int(input("Enter Employee ID: "))
        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")
        salary = int(input("Enter Salary: "))

        employees = add_employee(
            employees, employee_id, name, department
        )
        save_employees(employees)
        
    elif choice == "2":

        view_employees(employees)

    elif choice == "3":

        employee_id = int(input("Enter Employee ID: "))
        search_employee(employees, employee_id)

    elif choice == "4":

        employee_id = int(input("Enter Employee ID: "))
        new_department = input("Enter New Department: ")
        new_salary = int(input("Enter New Salary: "))

        employees = update_employee(
            employees, employee_id, new_department, new_salary
        )

        save_employees(employees)

    elif choice == "5":

        employee_id = int(input("Enter Employee ID: "))
        employees = delete_employee(employees, employee_id)

        save_employees(employees)

    elif choice == "6":

        print("Thank you for using Employee Management System!")
        break

    else:
        print("Invalid choice. Please try again.")