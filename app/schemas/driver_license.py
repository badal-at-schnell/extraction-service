from pydantic import BaseModel
from datetime import date
from typing import Optional

class DriverLicenseCreate(BaseModel):
    tln: Optional[str]
    tfn: Optional[str]
    tdl: Optional[str]
    fdl: Optional[str]
    fln: Optional[str]
    ffn: Optional[str]
    agency: Optional[str]
    date_issued: Optional[date]
    expiration_date: Optional[date]
    contact: Optional[str]
    address: Optional[str]
    approval_status: Optional[str]
    original_record_id: Optional[int]


class DriverLicenseContactCreate(BaseModel):
    contact: Optional[str]
