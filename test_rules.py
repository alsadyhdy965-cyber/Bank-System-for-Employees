from rules import check_leave, check_loan, validate_request


def test_leave_approved_for_active_employee():
    # Arrange
    emp = {"is_active": True, "leave_balance": 10}
    # Act
    approved, message = check_leave(emp, 5)
    # Assert
    assert approved is True


def test_leave_rejected_when_days_exceed_balance():
    # Arrange
    emp = {"is_active": True, "leave_balance": 10}
    # Act
    approved, message = check_leave(emp, 15)
    # Assert
    assert approved is False


def test_loan_approved_when_installment_is_low():
    # Arrange
    emp = {"is_active": True, "service_months": 12,
           "has_active_loan": False, "salary": 10000}
    # Act
    approved, message = check_loan(emp, 6000, 12)
    # Assert
    assert approved is True


def test_unknown_request_type_is_rejected():
    # Arrange
    emp = {"is_active": True}
    req = {"type": "bonus"}
    # Act
    approved, message = validate_request(emp, req)
    # Assert
    assert approved is False
