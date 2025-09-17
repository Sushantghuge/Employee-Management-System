from mongoengine import StringField,DateField,Document
from com.ems.manager.constants import Gender,BloodGroup,MeritalStatus
class Manager(Document):
    manager_name = StringField(required=True)
    address = StringField(required =True)
    phone_number = StringField(required=True)
    email = StringField(required=True)
    previous_experience = StringField(required = True)
    age = StringField(required=True)
    blood_grp = StringField(required=True,choices=[bld_grp.value for bld_grp in BloodGroup])
    gender = StringField(required=True,choices=[bld_grp.value for bld_grp in Gender])
    marital_status = StringField(required=True,choices=[merital.value for merital in MeritalStatus])  