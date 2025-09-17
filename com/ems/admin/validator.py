
from pydantic import BaseModel, field_validator

from com.ems.exception.app import AppValidationError

class AdminRequest(BaseModel):
    admin_name : str
    address :str
    phone_number : str
    email : str
    age : str
    blood_grp : str
    gender : str
    marital_status : str

    @field_validator("email")
    def validate_email(cls, v):
        if "@" not in v:
            raise AppValidationError("Invalid Email")
        return v
    