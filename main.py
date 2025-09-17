from fastapi import FastAPI
from com.ems.common.utils import Utility
from com.ems.employee.router import router as employee
from com.ems.manager.router import router as manager
from com.ems.admin.router   import router as admin
from com.ems.user.router  import router as user
from mongoengine import connect

app= FastAPI()
Utility.load_environments()
connect(
    # db="ems",
    host=Utility.environments["database_url"]
    # port=27017
)
@app.get("/")
def root():
    return{"message":"hello all"}
    
app.include_router(prefix="/api/v2/employee",router= employee)
app.include_router(prefix="/api/v2/manager",router=manager)
app.include_router(prefix="/api/v2/admin", router=admin)
app.include_router(prefix="/api/v2/user",router=user)