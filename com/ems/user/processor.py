from venv import logger
from com.ems.auth.helper import AuthHelper
from com.ems.common.constants import UserTypes
from com.ems.employee.processor import EmployeeProcessor
from com.ems.manager.processor import ManagerProcessor
from com.ems.admin.processor import AdminProcessor
from com.ems.exception.app import AppException
from passlib.context import CryptContext
from com.ems.user.model import User
from fastapi import HTTPException
from mongoengine import DoesNotExist



class UserProcessor:
    @staticmethod
    def register_user(user_data):
        user_type = user_data.user_type
        user_info = user_data.user_info
        user_reference = None
        try:
            if user_type == UserTypes.EMPLOYEE.value:
                user_reference = EmployeeProcessor.add_employee(user_info)
                logger.debug(f"Employee added with Employee_id:{user_reference} for registration")
            elif user_type == UserTypes.MANAGER.value:
                user_reference = ManagerProcessor.add_manager(user_info)
                logger.debug(f"Manager added with manager_id:{user_reference} for registration")
            elif user_type == UserTypes.ADMIN.value:
                user_reference = AdminProcessor.add_admin(user_info)
                logger.debug(f"Admin added with admin_id:{user_reference} for registration")
        except Exception:
            logger.error("Could not register user")
            raise AppException("Could not register user")
        else:
            pass_context = CryptContext(["sha256_crypt"])
            pass_hash = pass_context.hash(user_data.password)
            user = User(
                username = user_data.username,
                password = pass_hash,
                user_reference = user_reference,
                user_type = user_type
            ).save()
            logger.info(f"{user_type} registered Successfully")
            user = user.to_mongo().to_dict()
            user["_id"] = str(user["_id"])
            user.pop("password")
            return user
        
    @staticmethod
    def login_user(data):
        try:
            user = User.objects(username = data.get("username")).get()
            pass_context = CryptContext(["sha256_crypt"])
            validate = pass_context.verify(data.get("password"),user.password)
            if not validate:
                raise HTTPException(
                    status_code=401,
                    detail="Could not validate credentials",
                    headers = {"WWW-Authenticate": "Bearer"}
                )
        except DoesNotExist:
            raise AppException("user not found")
        return AuthHelper.generate_token_for_user(user)
        