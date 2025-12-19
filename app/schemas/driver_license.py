from pydantic import BaseModel
from datetime import date
from typing import Optional


class DriverLicenseContactCreate(BaseModel):
    contact: Optional[str]


class DriverLicenseCreate(BaseModel):
    tln: Optional[str]
    tfn: Optional[str]
    tdl: Optional[str]
    fdl: Optional[str]
    fln: Optional[str]
    ffn: Optional[str]
    agency: Optional[str]
    date_issued: Optional[date]
    contact: Optional[DriverLicenseContactCreate]
