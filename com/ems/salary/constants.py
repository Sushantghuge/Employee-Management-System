from enum import Enum

class Allowances(str,Enum):
    TRAVEL = "Travel"
    MEDICAL = "Medical"
    
class Status(str,Enum):
    PAID = "paid"
    UNPAID = "Unpaid"