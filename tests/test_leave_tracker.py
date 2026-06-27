"""Tests for the Employee and LeaveTracker classes."""

import json
import os
import sys

import pytest

# Allow importing the modules from the project root.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from employee import Employee
from leave_tracker import LeaveTracker


@pytest.fixture
def storage(tmp_path):
    """Return a temporary JSON path so tests never touch the real file."""
    return str(tmp_path / "employees.json")


def test_new_employee_has_default_balance():
    employee = Employee("E1", "Alice")
    assert employee.leave_balance == 20


def test_apply_leave_reduces_balance():
    employee = Employee("E1", "Alice")
    employee.apply_leave(5)
    assert employee.leave_balance == 15


def test_apply_leave_rejects_non_positive_days():
    employee = Employee("E1", "Alice")
    with pytest.raises(ValueError):
        employee.apply_leave(0)


def test_apply_leave_rejects_more_than_balance():
    employee = Employee("E1", "Alice", leave_balance=3)
    with pytest.raises(ValueError):
        employee.apply_leave(5)


def test_employee_round_trips_through_dict():
    employee = Employee("E1", "Alice", leave_balance=12)
    restored = Employee.from_dict(employee.to_dict())
    assert restored.emp_id == "E1"
    assert restored.name == "Alice"
    assert restored.leave_balance == 12


def test_add_employee_and_get_balance(storage):
    tracker = LeaveTracker(storage)
    tracker.add_employee("E1", "Alice")
    assert tracker.get_leave_balance("E1") == 20


def test_add_duplicate_employee_raises(storage):
    tracker = LeaveTracker(storage)
    tracker.add_employee("E1", "Alice")
    with pytest.raises(ValueError):
        tracker.add_employee("E1", "Bob")


def test_apply_leave_through_tracker(storage):
    tracker = LeaveTracker(storage)
    tracker.add_employee("E1", "Alice")
    tracker.apply_leave("E1", 4)
    assert tracker.get_leave_balance("E1") == 16


def test_unknown_employee_raises_keyerror(storage):
    tracker = LeaveTracker(storage)
    with pytest.raises(KeyError):
        tracker.get_leave_balance("missing")


def test_get_all_employees_returns_all(storage):
    tracker = LeaveTracker(storage)
    tracker.add_employee("E1", "Alice")
    tracker.add_employee("E2", "Bob")
    assert len(tracker.get_all_employees()) == 2


def test_load_creates_file_if_missing(storage):
    assert not os.path.exists(storage)
    LeaveTracker(storage)
    assert os.path.exists(storage)


def test_data_persists_between_instances(storage):
    # First instance adds data and applies leave.
    first = LeaveTracker(storage)
    first.add_employee("E1", "Alice")
    first.apply_leave("E1", 5)

    # A fresh instance loads the same file and sees the saved balance.
    second = LeaveTracker(storage)
    assert second.get_leave_balance("E1") == 15


def test_saved_file_contains_valid_json(storage):
    tracker = LeaveTracker(storage)
    tracker.add_employee("E1", "Alice")
    with open(storage, "r", encoding="utf-8") as file:
        data = json.load(file)
    assert data == [{"emp_id": "E1", "name": "Alice", "leave_balance": 20}]
