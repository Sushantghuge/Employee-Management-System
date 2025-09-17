from fastapi import APIRouter
from com.ems.user.processor import UserProcessor
from com.ems.user.response import Response
from com.ems.user.validator import UserLoginRequest, UserRegistrationResponse

router = APIRouter()

@router.post("/user_registration",response_model=Response)
def user_registration(user_data: UserRegistrationResponse):
    user = UserProcessor.register_user(user_data)
    return Response(
        data=user,
        message= f"{user_data.user_type} registered successfully"
    )

@router.post(path="/login",response_model=Response)
def user_login(data:UserLoginRequest):
    token = UserProcessor.login_user(data.dict())
    return Response(
        data=f"Bearer {token}"
    ) 

