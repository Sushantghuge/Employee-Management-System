
from fastapi import Security
from fastapi.routing import APIRouter
from com.ems.auth.helper import AuthHelper
from com.ems.manager.processor import ManagerProcessor
from com.ems.manager.response import Response
from com.ems.manager.validator import ManagerRequest
from com.ems.user.model import User


router=APIRouter()

@router.post("/add",response_model=Response)
def add_manager(data:ManagerRequest,user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["manager : add"])):
    manager_id = ManagerProcessor.add_manager(data.dict())
    return Response(
        message="manager added Successfully",
        data=manager_id
    )

@router.get("/{manager_id}")
def get_manager(manager_id : str ,user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["manager : view"])):
    manager_info = ManagerProcessor.get_manager(manager_id)
    return Response(
        message ="Get manager Successfully",
        data = manager_info
    )

@router.put("/{manager_id}")
def update_manager(manager_id : str,data : dict ,user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["manager : update"])):
    ManagerProcessor.update_manager(manager_id,data)
    return Response(
        message = "manager updated Suceessfully"
    )

@router.delete("/{manager_id}")
def delete_manager(manager_id : str ,user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["manager : delete "])):
    ManagerProcessor.delete_manager(manager_id)
    return Response(
        message = "Manager Deleted Successfully"
    )

@router.get("/list/get_all_manager")
def get_all_manager(user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["manager : view"])):
    manager_list = ManagerProcessor.get_all_manager()
    return Response(
        message =" all Manager Get Successfully",
        data= manager_list
    )