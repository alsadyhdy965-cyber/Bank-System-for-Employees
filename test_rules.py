python
from rules import can_approve_request


def test_manager_can_approve_valid_amount():
    # Arrange
    role = "manager"
    amount = 500.0
    # Act
    result = can_approve_request(role, amount)
    # Assert
    assert result is True


def test_employee_cannot_approve():
    # Arrange
    role = "employee"
    amount = 500.0
    # Act
    result = can_approve_request(role, amount)
    # Assert
    assert result is False


def test_negative_amount_returns_false():
    # Arrange
    role = "manager"
    amount = -100.0
    # Act
    result = can_approve_request(role, amount)
    # Assert
    assert result is False


def test_empty_role_returns_false():
    # Arrange
    role = ""
    amount = 500.0
    # Act
    result = can_approve_request(role, amount)
    # Assert
    assert result is False
