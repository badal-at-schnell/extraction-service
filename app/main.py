from fastapi import FastAPI
from app.api import driver_license, vehicle_registration

app = FastAPI(title="Document Extraction Service")

app.include_router(driver_license.router)
app.include_router(vehicle_registration.router)
