from datetime import datetime
from mongoengine import Document,StringField,DateField
from com.ems.common.constants import UserTypes

class User(Document):
    username = StringField(required=True)
    password = StringField(required = True)
    creation_date = DateField(default=datetime.now())
    user_type = StringField(required=True, choices=([user_type for user_type in UserTypes]))
    user_reference = StringField(required = True)
