
from fastapi import Security
from fastapi.routing import APIRouter
from com.ems.admin.processor import AdminProcessor
from com.ems.admin.response import Response
from com.ems.admin.validator import AdminRequest
from com.ems.auth.helper import AuthHelper
from com.ems.user.model import User


router=APIRouter()

@router.post("/add",response_model=Response)
def add_admin(data:AdminRequest,user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["admin : add"])):
    admin_id = AdminProcessor.add_admin(data.dict())
    return Response(
        message="admin added Successfully",
        data=admin_id
    )

@router.get("/{admin_id}")
def get_admin(admin_id : str ,user:User=Security(AuthHelper.validate_token_and_get_user,scopes= ["admin : view"])):
    admin_info = AdminProcessor.get_admin(admin_id)
    return Response(
        message ="Get admin Successfully",
        data = admin_info
    )

@router.put("/{admin_id}")
def update_admin(admin_id : str,data : dict,user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["admin : update"])):
    AdminProcessor.update_admin(admin_id,data)
    return Response(
        message = "admin updated Suceessfully"
    )

@router.delete("/{admin_id}")
def delete_admin(admin_id : str,user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["admin : delete"])):
    AdminProcessor.delete_admin(admin_id)
    return Response(
        message = "Admin Deleted Successfully"
    )

@router.get("/list/get_all_admin")
def get_all_admin(user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["admin : view"])):
    admin_list = AdminProcessor.get_all_admin()
    return Response(
        message =" all Admin Get Successfully",
        data= admin_list
    )