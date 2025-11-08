#Objective - Create a simplified Employee Management System (EMS). This project will cover control structures, functions, and object-oriented #programming concepts to manage employee data.
### Employee Management System (EMS)
# Developed by Raunak Kumar

# Step 1 - Initialize Employee Data
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Ravi', 'age': 30, 'department': 'IT', 'salary': 60000},
    103: {'name': 'Priya', 'age': 25, 'department': 'Finance', 'salary': 55000}
}


# Step 3 - Add Employee Functionality
def add_employee():
    try:
        emp_id = int(input("Enter Employee ID: "))
        if emp_id in employees:
            print("Employee ID already exists! Please try a different ID.")
            return

        name = input("Enter Employee Name: ")
        age = int(input("Enter Employee Age: "))
        department = input("Enter Employee Department: ")
        salary = float(input("Enter Employee Salary: "))

        employees[emp_id] = {
            'name': name,
            'age': age,
            'department': department,
            'salary': salary
        }
        print(f"Employee '{name}' added successfully!\n")

    except ValueError:
        print("Invalid input! Please enter correct data types.\n")


# Step 4 - View All Employees
def view_employees():
    if not employees:
        print("No employees available.\n")
        return

    print("\n-------------------- Employee List --------------------")
    print(f"{'ID':<10}{'Name':<15}{'Age':<10}{'Department':<15}{'Salary':<10}")
    print("-------------------------------------------------------")

    for emp_id, details in employees.items():
        print(f"{emp_id:<10}{details['name']:<15}{details['age']:<10}{details['department']:<15}{details['salary']:<10.2f}")

    print("-------------------------------------------------------\n")


# Step 5 - Search Employee by ID
def search_employee():
    try:
        emp_id = int(input("Enter Employee ID to search: "))
        if emp_id in employees:
            emp = employees[emp_id]
            print("\nEmployee Found:")
            print(f"Name: {emp['name']}")
            print(f"Age: {emp['age']}")
            print(f"Department: {emp['department']}")
            print(f"Salary: {emp['salary']}\n")
        else:
            print("Employee not found.\n")

    except ValueError:
        print("Please enter a valid numeric Employee ID.\n")


# Step 2 & 6 - Main Menu and Exit Option
def main_menu():
    while True:
        print("========= Employee Management System =========")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        print("==============================================")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("\nThank you for using the Employee Management System!")
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 4.\n")


# Run the Program
if __name__ == "__main__":
    main_menu()
