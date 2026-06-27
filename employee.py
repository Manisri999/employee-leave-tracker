"""Employee module: defines the Employee class used by the leave tracker."""


class Employee:
    """Represents a single employee and their leave balance."""

    # Every new employee starts with this many leave days.
    DEFAULT_LEAVE_BALANCE = 20

    def __init__(self, emp_id, name, leave_balance=DEFAULT_LEAVE_BALANCE):
        """Create an employee.

        Args:
            emp_id: Unique identifier for the employee.
            name: Employee's full name.
            leave_balance: Starting leave days (defaults to 20).
        """
        self.emp_id = emp_id
        self.name = name
        self.leave_balance = leave_balance

    def apply_leave(self, days):
        """Deduct leave days from the balance.

        Raises:
            ValueError: If days is not positive or exceeds the balance.
        """
        if days <= 0:
            raise ValueError("Leave days must be greater than zero.")
        if days > self.leave_balance:
            raise ValueError(
                f"Not enough balance. Available: {self.leave_balance} day(s)."
            )
        self.leave_balance -= days

    def to_dict(self):
        """Convert this employee into a plain dict for JSON storage."""
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "leave_balance": self.leave_balance,
        }

    @classmethod
    def from_dict(cls, data):
        """Rebuild an Employee from a dict loaded from JSON."""
        return cls(data["emp_id"], data["name"], data["leave_balance"])

    def __str__(self):
        """Human-readable summary used when displaying employees."""
        return f"[{self.emp_id}] {self.name} - {self.leave_balance} day(s) left"
