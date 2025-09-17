from enum import Enum

from enum import Enum
class UserTypes(str,Enum):
    EMPLOYEE = "employee"
    MANAGER  = "manager"
    ADMIN    =  "admin"


EMPLOYEE_ACCESS = ["employee : view" ,"employee : update"]
MANAGER_ACCESS  = EMPLOYEE_ACCESS + ["manager : view","manager : update","employee : add","employee : delete"]
ADMIN_ACCESS  = MANAGER_ACCESS + ["admin : view","admin : update","manager : add", "manager : delete "]

ACCESS_LEVELS = {
    "employee" : EMPLOYEE_ACCESS,
    "manager"  : MANAGER_ACCESS,
    "admin"    : ADMIN_ACCESS
}