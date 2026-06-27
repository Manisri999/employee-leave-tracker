"""Leave tracker module: manages a collection of employees and their leave.

Employee data is persisted to a JSON file so balances survive between runs.
"""

import json
import os

from employee import Employee


class LeaveTracker:
    """Stores employees, persists them to JSON, and provides leave operations."""

    def __init__(self, storage_path="employees.json"):
        # File where employee data is saved and loaded from.
        self.storage_path = storage_path
        # Maps employee id -> Employee object for fast lookup.
        self.employees = {}
        # Load any previously saved data on startup.
        self.load()

    def add_employee(self, emp_id, name, leave_balance=Employee.DEFAULT_LEAVE_BALANCE):
        """Add a new employee and save to disk.

        Raises:
            ValueError: If an employee with the same id already exists.
        """
        if emp_id in self.employees:
            raise ValueError(f"Employee id '{emp_id}' already exists.")
        self.employees[emp_id] = Employee(emp_id, name, leave_balance)
        self.save()

    def apply_leave(self, emp_id, days):
        """Apply leave for a given employee and save to disk.

        Raises:
            KeyError: If the employee id is not found.
        """
        employee = self._get_employee(emp_id)
        employee.apply_leave(days)
        self.save()

    def get_leave_balance(self, emp_id):
        """Return the remaining leave balance for an employee."""
        return self._get_employee(emp_id).leave_balance

    def get_all_employees(self):
        """Return a list of all employees."""
        return list(self.employees.values())

    def save(self):
        """Write all employees to the JSON storage file."""
        data = [employee.to_dict() for employee in self.employees.values()]
        with open(self.storage_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def load(self):
        """Load employees from the JSON file, creating it if missing."""
        # Nothing to load yet: create an empty file and return.
        if not os.path.exists(self.storage_path):
            self.save()
            return
        with open(self.storage_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        self.employees = {
            item["emp_id"]: Employee.from_dict(item) for item in data
        }

    def _get_employee(self, emp_id):
        """Internal helper: fetch an employee or raise a clear error."""
        if emp_id not in self.employees:
            raise KeyError(f"Employee id '{emp_id}' not found.")
        return self.employees[emp_id]
