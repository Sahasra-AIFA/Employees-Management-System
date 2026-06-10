from fastapi import FastAPI, APIRouter

# custom imports
from app.routers.user_router import router as user_router
from app.routers.departments_router import router as departments_router
from app.routers.employee_router import router as employee_router

# Adding the routers
app_router = APIRouter()  # AI_AAgent_infra
app_router.include_router(user_router)
app_router.include_router(departments_router)  # Prefix /departments
app_router.include_router(employee_router)  # Prefix /users


def start_router():
    """
    Start the main router and add all the routers to the main router.
    """
    api = FastAPI()  # Adding the routers
    api.include_router(app_router)  # Adding the routers to the main router
    return api  # Return the main router

# app_api = start_router()  
api_router = app_router