from datetime import datetime, timedelta
from typing import List
from venv import logger
from fastapi.security import SecurityScopes
from mongoengine import DoesNotExist
from fastapi import HTTPException, Request
from jose import JWTError,jwt
from com.ems.common.constants import ACCESS_LEVELS
from com.ems.common.utils import Utility
from com.ems.exception.app import AppException
from com.ems.user.model import User


class AuthHelper:
    __SECRET_KEY = Utility.environments.get("security",{}).get("secret_key")
    @staticmethod
    def generate_token_for_user(user: User, expiry: int = 30):
        try:
            access = ACCESS_LEVELS.get(user.user_type,[])
            expiry = datetime.now() + timedelta(minutes=expiry)
            token_data = {
                "sub" : user.username,
                "exp" : expiry,
                "access" : access
            }
            token =jwt.encode(
                token_data,
                Utility.environments.get("security",{}).get("secret_key"),
                Utility.environments.get("security",{}).get("algorithm")
            )
            return token
        except JWTError as ex:
            raise AppException("could not generate token for user")
        
    @staticmethod
    def validate_token_and_get_user(scopes:SecurityScopes,req:Request):
        token = req.headers.get("Authorization")
        if token and token.strip() is None:
            raise HTTPException(
                status_code=401,
                detail="Provide a Valid token",
                headers = {"WWW-Authenticate": "Bearer"}
        )
        if not token.startswith('Bearer'):
            raise HTTPException(
                status_code=401,
                detail="invalid token,must start with Bearer",
                headers = {"WWW-Authenticate": "Bearer"}
            )
        token_string = token.split()[1]
  
        try:
            decoded_token = jwt.decode(
            token_string,
            Utility.environments.get("security",{}).get("secret_key"),
            Utility.environments.get("security",{}).get("algorithm")
            )
        except Exception as ex:
            logger.error(f"Exception found during Authentication of token {str(ex)}")
            raise HTTPException(
                status_code=401,
                detail="Could not validate token",
                headers = {"WWW-Authenticate": "Bearer"}
            )
  
        try:
            user_from_token = decoded_token.get("sub")
            user = User.objects(username=user_from_token).get()
            logger.debug(f"User logged in,{user.username}")
        except DoesNotExist:
            logger.error("user does not exist")
            raise HTTPException(
                status_code=401,
                detail="Could not validate credentials",
                headers = {"WWW-Authenticate": "Bearer"}
            )
        user_access = decoded_token.get("access",[])
        AuthHelper.__validate_scope(scopes,user_access)
        return user
        
    @staticmethod
    def __validate_scope(scopes:SecurityScopes,user_access:List):
        for scope in scopes.scopes:
            if scope not in user_access:
                    raise HTTPException(
                    status_code=401,
                    detail=f"Unauthorized User, not access to perform action",
                    headers={"WWW-Authenticate":"Bearer"}
                   )   
        pass
  
