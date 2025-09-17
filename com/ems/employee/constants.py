from enum import Enum
class Gender(str,Enum):
    MALE = "Male"
    FEMALE = "Female"
    TRANS = "TransGender"

class BloodGroup(str,Enum):
    A_POSITIVE = "A+"
    A_NEGATIVE = "A-"
    B_POSITIVE = "B+"
    B_NEGATIVE = "B-"
    AB_POSITIVE = "AB+"
    AB_NEGATIVE = "AB-"
    O_POSITIVE = "O+"
    O_NEGATIVE = "O-"

class MeritalStatus(str,Enum):
    MARRIED = "Married"
    UNMARRIED = "Unmarried"

class Designation(str,Enum):
    SENIOUR_MANAGER = "Seniour_manager"
    MANAGER = "Manager"
    TEAM_LEAD = "Team_lead"
    SOFTWARE_ENGINEER = "Software_Engineer"

class Department(str,Enum):
    QUALITY_ASSURANCE = "Quality_Assurance"
    SOFTWARE_DEVELOPMENT = "Software_development"
    CYBERSECURITY = "Cybersecurity"
    AIML = "Aiml"
    CLOUD_OPERATION = "Cloud_Operation"
