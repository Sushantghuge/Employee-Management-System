from com.ems.exception.app import AppException, AppValidationError
from com.ems.manager.model import Manager
from mongoengine import DoesNotExist
from loguru import logger

class ManagerProcessor:
    @staticmethod
    def add_manager(data: dict) -> str:
        try:
            manager_id = Manager(**data).save()
            manager_id = str(manager_id.to_mongo().to_dict().get("_id"))
        except AppValidationError as ex:
            logger.error(f"could not save manager:{data}")
            raise AppException(f"could not save manager:{ex}")
        else:
            logger.info("manager added successfully")
            return manager_id 
    
    @staticmethod
    def get_manager(manager_id : str):
        try:
            manager = Manager.objects(id = manager_id).get()
            logger.info(f"manager fetched successfully , ID: {manager_id}")
        except DoesNotExist:
            logger.error(f"Manager does not exist , ID: {manager_id}")
            raise AppException("Manager does not exist")
        manager_info = manager.to_mongo().to_dict()
        manager_info["_id"] = str(manager_info["_id"])
        return manager_info
    
    @staticmethod
    def update_manager(manager_id : str,data: dict):
        try:
            manager = Manager.objects(id=manager_id).first()
            if manager:
                manager.manager_name = data.get("manager_name")
                manager.address       = data.get("address")
                manager.phone_number  = data.get("phone_number")
                manager.email         = data.get("email")
                manager.previous_experience = data.get("previous_experience")
                manager.age           = data.get("age")
                manager.blood_grp     = data.get("blood_grp")
                manager.gender        = data.get("gender")
                manager.marital_status = data.get("marital_status")
                manager.save()
            else:
                logger.warning(f"Manager not found for update , ID: {manager_id}")
                raise AppException("manager not found")
        except Exception as ex:
            logger.error(f"Error while updating manager , ID: {manager_id} ,Error: {ex}")
            raise AppException("Manager not found")   
            
    @staticmethod
    def delete_manager(manager_id : str):
        try:
            manager = Manager.objects(id=manager_id).first()
            if not manager:
                logger.warning(f"manager not found for delete , ID: {manager_id}")
                return False
            manager.delete()
            logger.info(f"manager deleted successfully ,ID: {manager_id}")
            return True
        except DoesNotExist:
            raise AppException("manager not found")
    
    @staticmethod
    def get_all_manager():
        try:
            manager_list = list()
            data = list(Manager.objects())
            for manager in data:
                val = manager.to_mongo().to_dict()
                val["_id"] = str(val["_id"])
                manager_list.append(val)
                logger.info(f"Fetched all manager ")
            return manager_list
        
        except AppValidationError as e:
            logger.error(f"Validation error while fetching manager: {e}")
            raise AppException(f"validation error while fetching manager:{str(e)}")