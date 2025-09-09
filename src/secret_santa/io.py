import csv
from typing import List, Dict, Optional
from .models import Employee

def read_employees(path: str) -> List[Employee]:
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or 'Employee_Name' not in reader.fieldnames or 'Employee_EmailID' not in reader.fieldnames:
            raise ValueError("Employees CSV must have headers: Employee_Name, Employee_EmailID")
        employees = []
        seen = set()
        for r in reader:
            name = (r.get('Employee_Name') or '').strip()
            email = (r.get('Employee_EmailID') or '').strip().lower()
            if not name or not email:
                continue
            if email in seen:
                raise ValueError(f"Duplicate email in employee CSV: {email}")
            seen.add(email)
            employees.append(Employee(name, email))
    return employees

def read_previous_assignments(path: Optional[str]) -> Dict[str, str]:
    """Return mapping giver_email -> secret_child_email"""
    if not path:
        return {}
    prev = {}
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or 'Employee_EmailID' not in reader.fieldnames or 'Secret_Child_EmailID' not in reader.fieldnames:
            raise ValueError("Previous assignments CSV must contain Employee_EmailID and Secret_Child_EmailID")
        for r in reader:
            giver = (r.get('Employee_EmailID') or '').strip().lower()
            child = (r.get('Secret_Child_EmailID') or '').strip().lower()
            if giver and child:
                prev[giver] = child
    return prev

def write_assignments(path: str, assignments: Dict[str, str], email_to_employee: Dict[str, Employee]) -> None:
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Employee_Name', 'Employee_EmailID', 'Secret_Child_Name', 'Secret_Child_EmailID'])
        for giver_email, child_email in assignments.items():
            giver = email_to_employee[giver_email]
            child = email_to_employee[child_email]
            writer.writerow([giver.name, giver.email, child.name, child.email])
