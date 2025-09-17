from pydantic import BaseModel

from com.ems.common.constants import UserTypes


class UserRegistrationResponse(BaseModel):
    username : str
    password : str
    user_type : UserTypes
    user_info : dict

class UserLoginRequest(BaseModel):
    username : str
    password : str