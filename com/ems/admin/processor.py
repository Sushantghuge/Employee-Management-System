from com.ems.admin.model import Admin
from com.ems.exception.app import AppException, AppValidationError
from loguru import logger
from mongoengine import DoesNotExist

class AdminProcessor:
    @staticmethod
    def add_admin(data: dict) -> str:
        try:
            admin_id = Admin(**data).save()
            admin_id = str(admin_id.to_mongo().to_dict().get("_id"))
        except AppValidationError as ex:
            logger.error(f"Could not save admin:{data}")
            raise AppValidationError(f"could not save admin:{ex}")
        else:
            logger.info("admin added Successfully") 
            return admin_id 
    
    @staticmethod
    def get_admin(admin_id : str):
        try:
            admin = Admin.objects(id = admin_id).get()
            logger.info(f" admin fetched successfully , ID: {admin_id}")
        except DoesNotExist:
            logger.error(f"admin does not exist , ID: {admin_id}")
            raise AppException("admin does not exist")
        admin_info = admin.to_mongo().to_dict()
        admin_info["_id"] = str(admin_info["_id"])
        return admin_info
    
    @staticmethod
    def update_admin(admin_id : str,data: dict):
        try:
            admin = Admin.objects(id=admin_id).first()
            if admin:
                admin.admin_name = data.get("admin_name")
                admin.address       = data.get("address")
                admin.phone_number  = data.get("phone_number")
                admin.email         = data.get("email")
                admin.age           = data.get("age")
                admin.blood_grp     = data.get("blood_grp")
                admin.gender        = data.get("gender")
                admin.marital_status = data.get("marital_status")
            else:
                logger.warning(f"admin not found for update , ID: {admin_id}")
                raise AppException("admin not found")
        except Exception as ex:
            logger.error(f"Error while updating admin , ID: {admin_id} ,Error: {ex}")
            raise AppException("admin not found")
            
    @staticmethod
    def delete_admin(admin_id : str):
        try:
            admin = Admin.objects(id=admin_id).first()
            if not admin:
                logger.warning(f"admin not found for delete , ID: {admin_id}")
                return False
            admin.delete()
            logger.info(f"admin deleted successfully ,ID: {admin_id}")
            return True
        except DoesNotExist:
            raise AppException("admin not found")
    
    @staticmethod
    def get_all_admin():
        try:
            admin_list = list()
            data = list(Admin.objects())
            for admin in data:
                val = admin.to_mongo().to_dict()
                val["_id"] = str(val["_id"])
                admin_list.append(val)
                logger.info(f"Fetched all admin ")
            return admin_list
        
        except AppValidationError as e:
            logger.error(f"Validation error while fetching admin: {e}")
            raise AppException(f"validation error while fetching admin:{str(e)}")