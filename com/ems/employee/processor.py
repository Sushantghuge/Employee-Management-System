from com.ems.employee.model import Employee
from com.ems.exception.app import AppException, AppValidationError
from mongoengine import DoesNotExist
from loguru import logger

class EmployeeProcessor:
    @staticmethod
    def add_employee(data: dict) -> str:
        try:
            employee_id = Employee(**data).save()
            employee_id = str(employee_id.to_mongo().to_dict().get("_id"))
        except AppValidationError as ex:
            logger.error(f"could not save employee: {data}")
            raise AppException(f"could not save employee;{ex}")
        else:
            logger.info("employee added Successfully")
        return employee_id 
    
    @staticmethod
    def get_employee(employee_id : str):
        try:
            employee = Employee.objects(id = employee_id).get()
            logger.info(f"Employee fetched successfully , ID: {employee_id}")
        except DoesNotExist:
            logger.error(f"Employee does not exist , ID: {employee_id}")
            raise AppException("employee does not exist")
        employee_info = employee.to_mongo().to_dict()
        employee_info["_id"] = str(employee_info["_id"])
        return employee_info
    
    @staticmethod
    def update_employee(employee_id : str,data: dict):
        try:
            employee = Employee.objects(id=employee_id).first()
            if employee:
                employee.employee_name = data.get("employee_name")
                employee.address       = data.get("address")
                employee.phone_number  = data.get("phone_number")
                employee.email         = data.get("email")
                employee.qualification = data.get("qualification")
                employee.previous_experience = data.get("previous_experience")
                employee.age           = data.get("age")
                employee.blood_grp     = data.get("blood_grp")
                employee.gender        = data.get("gender")
                employee.marital_status = data.get("marital_status")
                employee.designation    = data.get("designation")
                employee.department     = data.get("department")
                employee.save()
            else:
                logger.warning(f"Employee not found for update , ID: {employee_id}")
                raise AppException("Employee not found")
        except Exception as ex:
            logger.error(f"Error while updating employee , ID: {employee_id} ,Error: {ex}")
            raise AppException("Employee not found")

            
    @staticmethod
    def delete_employee(employee_id : str):
        try:
            employee = Employee.objects(id=employee_id).first()
            if not employee:
                logger.warning(f"Employee not found for delete , ID: {employee_id}")
                return False
            employee.delete()
            logger.info(f"Employee deleted successfully ,ID: {employee_id}")
            return True
        except DoesNotExist:
            raise AppException("Employee Not found")
    
    @staticmethod
    def get_all_employee():
        try:
            employee_list = list()
            data = list(Employee.objects())
            for employee in data:
                val = employee.to_mongo().to_dict()
                val["_id"] = str(val["_id"])
                employee_list.append(val)
                logger.info(f"Fetched all employees ")
            return employee_list
        except AppValidationError as e:
            logger.error(f"Validation error while fetching employees: {e}")
            raise AppException(f"validation error while fetching employee:{str(e)}")