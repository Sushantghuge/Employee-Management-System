from mongoengine import StringField,Document,DateField

from com.ems.salary.constants import Allowances, Status
class Salary(Document):
    employee_id = StringField(required = True)
    basic_salary = StringField(requird = True)
    allowances = StringField(required = True,choices=[allowances.value for allowances in Allowances])
    payment_date = DateField(required = True)
    status = StringField(required = True,choices=[status.value for status in Status]) 