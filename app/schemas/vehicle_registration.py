from pydantic import BaseModel
from datetime import date
from typing import Optional, List


# UNDERCOVER

class VehicleRegistrationUndercoverCreate(BaseModel):
    lic_number: Optional[str]
    vin: Optional[str]
    registered_owner: Optional[str]
    make: Optional[str]
    yr_mdl: Optional[str]
    yr_sold: Optional[str]
    cls: Optional[str]
    type_license: Optional[str]
    body_type_model: Optional[str]
    type_vehicle: Optional[str]

    mp: Optional[str]
    mo: Optional[str]
    axl: Optional[str]
    wc: Optional[str]
    unladen_weight: Optional[str]
    certs_typed: Optional[str]

    expiration_date: Optional[date]
    date_issued: Optional[date]
    date_received: Optional[date]
    amount_paid: Optional[str]
    use_tax: Optional[str]
    sticker_issued: Optional[str]
    year: Optional[str]
    document_type: Optional[str]
    lien_holder: Optional[str]
    pic: Optional[str]


# FICTITIOUS

class VehicleRegistrationFictitiousCreate(BaseModel):
    lic_number: Optional[str]
    vin: Optional[str]
    registered_owner: Optional[str]
    make: Optional[str]
    yr_mdl: Optional[str]
    yr_sold: Optional[str]

    type_license: Optional[str]
    type_vehicle: Optional[str]
    date_issued: Optional[date]
    expiration_date: Optional[date]

    amount_paid: Optional[str]
    use_tax: Optional[str]
    sticker_issued: Optional[str]

    mp: Optional[str]
    mo: Optional[str]
    axl: Optional[str]
    wc: Optional[str]
    unladen_weight: Optional[str]
    certs_typed: Optional[str]


# RECIPROCAL RECEIVED

class VehicleRegistrationReciprocalReceivedCreate(BaseModel):
    registered_owner: Optional[str]
    expiration_date: Optional[date]
    date_received: Optional[date]


# MASTER (ROOT OBJECT)

class VehicleRegistrationCreate(BaseModel):
    lic_number: Optional[str]
    vin: Optional[str]
    registered_owner: Optional[str]
    cls: Optional[str]
    unladen_weight: Optional[str]
    make: Optional[str]
    yr_mdl: Optional[str]
    yr_sold: Optional[str]
    body_type_model: Optional[str]
    type_license: Optional[str]
    type_vehicle: Optional[str]

    expiration_date: Optional[date]
    date_issued: Optional[date]
    date_received: Optional[date]

    amount_paid: Optional[str]
    use_tax: Optional[str]
    sticker_issued: Optional[str]
    certs_typed: Optional[str]

    mp: Optional[str]
    mo: Optional[str]
    axl: Optional[str]
    wc: Optional[str]
    cc_alco: Optional[str]
    type_vehicle_use: Optional[str]

    undercover: Optional[List[VehicleRegistrationUndercoverCreate]]
    fictitious: Optional[List[VehicleRegistrationFictitiousCreate]]
    reciprocal_received: Optional[List[VehicleRegistrationReciprocalReceivedCreate]]
