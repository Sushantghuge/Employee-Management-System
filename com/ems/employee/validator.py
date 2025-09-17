from pydantic import BaseModel, field_validator
from com.ems.employee.constants import BloodGroup, Gender, MeritalStatus,Designation,Department
from com.ems.exception.app import AppValidationError

class EmployeeRequest(BaseModel):
    employee_name: str
    address: str
    phone_number: str
    email: str
    qualification: str
    previous_experience: str
    age: str
    blood_grp: BloodGroup
    gender: Gender
    marital_status: MeritalStatus
    designation: Designation
    department : Department
    @field_validator("age")
    def validate_age(cls, v):
        if int(v) < 21:
            raise AppValidationError("Cannot add employee whose Age is less than 21")
        return v

    @field_validator("email")
    def validate_email(cls, v):
        if "@" not in v:
            raise AppValidationError("Invalid Email")
        return v
