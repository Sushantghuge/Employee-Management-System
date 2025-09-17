
from pydantic import BaseModel, field_validator

from com.ems.exception.app import AppValidationError

class ManagerRequest(BaseModel):
    manager_name : str
    address :str
    phone_number : str
    email : str
    previous_experience : str
    age : str
    blood_grp : str
    gender : str
    marital_status : str

    @field_validator("email")
    def validate_email(cls, v):
        if "@" not in v:
            raise AppValidationError("Invalid Email")
        return v

    