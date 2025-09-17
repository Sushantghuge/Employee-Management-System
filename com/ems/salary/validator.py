from pydantic import BaseModel

class EmployeeRequest(BaseModel):
    employee_id : str
    basic_salary : str
    allowances  : str
    payment_date : str
    status : str