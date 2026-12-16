# rules.py

def check_leave(emp, days):
    if not emp.get("is_active", False):
        return False, "حساب الموظف غير نشط"
    if days <= 0 or days > emp.get("leave_balance", 0):
        return False, "رصيد الإجازات غير كافٍ"
    return True, "تمت الموافقة على الإجازة"


def check_loan(emp, amount, months):
    if not emp.get("is_active", False):
        return False, "حساب الموظف غير نشط"
    if emp.get("service_months", 0) < 6:
        return False, "مدة الخدمة أقل من 6 أشهر"
    if emp.get("has_active_loan", False):
        return False, "يوجد سلفة سابقة لم تُسدد"
    if months <= 0 or (amount / months) > (emp.get("salary", 0) * 0.3):
        return False, "القسط يتجاوز 30% من الراتب"
    return True, "تمت الموافقة على السلفة"


def validate_request(emp, req):
    if req.get("type") == "leave":
        return check_leave(emp, req.get("days", 0))
    elif req.get("type") == "loan":
        return check_loan(emp, req.get("amount", 0), req.get("months", 12))
    return False, "نوع الطلب غير معروف"
