
from fastapi import Security
from fastapi.routing import APIRouter
from com.ems.auth.helper import AuthHelper
from com.ems.employee.processor import EmployeeProcessor
from com.ems.employee.response import Response
from com.ems.employee.validator import EmployeeRequest
from com.ems.user.model import User


router=APIRouter()

@router.post("/add",response_model=Response)
def add_employee(data:EmployeeRequest,user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["employee : add"])):
    employee_id = EmployeeProcessor.add_employee(data.dict())
    return Response(
        message="employee added Successfully",
        data=employee_id
    )

@router.get("/{employee_id}")
def get_employee(employee_id : str , user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["employee : view"])):
    employee_info = EmployeeProcessor.get_employee(employee_id)
    return Response(
        message ="Get employee Successfully",
        data = employee_info
    )

@router.put("/{employee_id}")
def update_employee(employee_id : str,data : dict ,user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["employee : update"])):
    EmployeeProcessor.update_employee(employee_id,data)
    return Response(
        message = "employee updated Suceessfully"
    )

@router.delete("/{employee_id}")
def delete_employee(employee_id : str ,user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["employee : delete"])):
    EmployeeProcessor.delete_employee(employee_id)
    return Response(
        message = "Employee Deleted Successfully"
    )

@router.get("/list/get_all_employee")
def get_all_employee(user:User=Security(AuthHelper.validate_token_and_get_user,scopes=["employee : view"])):
    employee_list = EmployeeProcessor.get_all_employee()
    return Response(
        message =" all employee Get Successfully",
        data= employee_list
    )