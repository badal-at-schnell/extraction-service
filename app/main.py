from fastapi import FastAPI
from app.api import driver_license, vehicle_registration
from app.db.session import engine
from app.db.base import Base
from app.models.driver_license import DriverLicense


from fastapi import FastAPI
from app.api import driver_license, vehicle_registration
from app.models.vehicle_registration import VehicleRegistrationMaster


app = FastAPI(title="Document Extraction Service")

app.include_router(driver_license.router)
app.include_router(vehicle_registration.router)

# Create all tables in the database (if they don't exist)
Base.metadata.create_all(bind=engine)

# Include your routers
app.include_router(driver_license.router)
app.include_router(vehicle_registration.router)
