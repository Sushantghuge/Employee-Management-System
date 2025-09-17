from mongoengine import StringField,DateField,Document
from com.ems.admin.constants import Gender,BloodGroup,MeritalStatus
class Admin(Document):
    admin_name = StringField(required=True)
    address = StringField(required =True)
    phone_number = StringField(required=True)
    email = StringField(required=True)
    age = StringField(required=True)
    blood_grp = StringField(required=True,choices=[bld_grp.value for bld_grp in BloodGroup])
    gender = StringField(required=True,choices=[bld_grp.value for bld_grp in Gender])
    marital_status = StringField(required=True,choices=[merital.value for merital in MeritalStatus]) 