"""Main program: a simple menu-driven CLI for the Employee Leave Tracker."""

from leave_tracker import LeaveTracker


def print_menu():
    """Display the available menu options."""
    print("\n=== Employee Leave Tracker ===")
    print("1. Add employee")
    print("2. Apply leave")
    print("3. View leave balance")
    print("4. Display all employees")
    print("5. Exit")


def handle_add_employee(tracker):
    """Prompt for details and add a new employee."""
    emp_id = input("Employee id: ").strip()
    name = input("Employee name: ").strip()
    try:
        tracker.add_employee(emp_id, name)
        print(f"Added employee '{name}'.")
    except ValueError as error:
        print(f"Error: {error}")


def handle_apply_leave(tracker):
    """Prompt for details and apply leave for an employee."""
    emp_id = input("Employee id: ").strip()
    try:
        days = int(input("Number of leave days: ").strip())
        tracker.apply_leave(emp_id, days)
        balance = tracker.get_leave_balance(emp_id)
        print(f"Leave applied. Remaining balance: {balance} day(s).")
    except ValueError as error:
        # Covers both invalid integers and leave validation errors.
        print(f"Error: {error}")
    except KeyError as error:
        print(f"Error: {error}")


def handle_view_balance(tracker):
    """Prompt for an id and show that employee's leave balance."""
    emp_id = input("Employee id: ").strip()
    try:
        balance = tracker.get_leave_balance(emp_id)
        print(f"Leave balance: {balance} day(s).")
    except KeyError as error:
        print(f"Error: {error}")


def handle_display_all(tracker):
    """Display every employee currently tracked."""
    employees = tracker.get_all_employees()
    if not employees:
        print("No employees added yet.")
        return
    print("\n--- All Employees ---")
    for employee in employees:
        print(employee)


def main():
    """Run the interactive menu loop."""
    tracker = LeaveTracker()

    # Map menu choices to their handler functions.
    actions = {
        "1": handle_add_employee,
        "2": handle_apply_leave,
        "3": handle_view_balance,
        "4": handle_display_all,
    }

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action(tracker)
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()
