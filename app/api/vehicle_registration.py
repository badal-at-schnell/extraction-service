from fastapi import APIRouter
from typing import Dict, Any, List
from app.utils.row_processor import process_rows

router = APIRouter(
    prefix="/vehicle-registration",
    tags=["Vehicle Registration"]
)

# FIELD MAPS

VR_MASTER_MAP = {
    "Lic_Number": "lic_number",
    "Vehicle_Identification_Number": "vin",
    "Registered_Owner": "registered_owner",
    "Cls": "cls",
    "Unladen_Weight": "unladen_weight",
    "Make": "make",
    "Yr_Mdl": "yr_mdl",
    "Yr_Sold": "yr_sold",
    "Body_Type_Model": "body_type_model",
    "Type_License": "type_license",
    "Type_Vehicle": "type_vehicle",
    "Expiration_Date": "expiration_date",
    "Date_Issued": "date_issued",
    "Date_Received": "date_received",
    "Amount_Paid": "amount_paid",
    "Use_Tax": "use_tax",
    "Sticker_Issued": "sticker_issued",
    "Certs_Typed": "certs_typed",
    "Mp": "mp",
    "Mo": "mo",
    "Axl": "axl",
    "Wc": "wc",
    "Cc_Alco": "cc_alco",
    "Type_Vehicle_Use": "type_vehicle_use",
}

VR_UNDERCOVER_MAP = {
    "Lic_Number": "lic_number",
    "Vehicle_Identification_Number": "vin",
    "Registered_Owner": "registered_owner",
    "Make": "make",
    "Yr_Mdl": "yr_mdl",
    "Yr_Sold": "yr_sold",
    "Cls": "cls",
    "Type_License": "type_license",
    "Body_Type_Model": "body_type_model",
    "Type_Vehicle": "type_vehicle",
    "Mp": "mp",
    "Mo": "mo",
    "Axl": "axl",
    "Wc": "wc",
    "Unladen_Weight": "unladen_weight",
    "Certs_Typed": "certs_typed",
    "Expiration_Date": "expiration_date",
    "Date_Issued": "date_issued",
    "Date_Received": "date_received",
    "Amount_Paid": "amount_paid",
    "Use_Tax": "use_tax",
    "Sticker_Issued": "sticker_issued",
}

VR_FICTITIOUS_MAP = {
    "Lic_Number": "lic_number",
    "Vehicle_Identification_Number": "vin",
    "Registered_Owner": "registered_owner",
    "Make": "make",
    "Yr_Mdl": "yr_mdl",
    "Yr_Sold": "yr_sold",
    "Type_License": "type_license",
    "Type_Vehicle": "type_vehicle",
    "Date_Issued": "date_issued",
    "Expiration_Date": "expiration_date",
    "Amount_Paid": "amount_paid",
    "Use_Tax": "use_tax",
    "Sticker_Issued": "sticker_issued",
    "Mp": "mp",
    "Mo": "mo",
    "Axl": "axl",
    "Wc": "wc",
    "Unladen_Weight": "unladen_weight",
    "Certs_Typed": "certs_typed",
}

VR_RECIPROCAL_RECEIVED_MAP = {
    "Registered_Owner": "registered_owner",
    "Expiration_Date": "expiration_date",
    "Date_Received": "date_received",
}

# API

@router.post("/extract")
def extract_vehicle_registration(payload: Dict[str, Any]):
    rows = payload.get("ListData", {}).get("Row", [])
    processed = process_rows(rows)

    records: List[Dict[str, Any]] = []

    for item in processed:
        fields = item["fields"]

        master = {
            target: fields.get(source)
            for source, target in VR_MASTER_MAP.items()
            if source in fields
        }

        undercover = {
            target: fields.get(source)
            for source, target in VR_UNDERCOVER_MAP.items()
            if source in fields
        }

        fictitious = {
            target: fields.get(source)
            for source, target in VR_FICTITIOUS_MAP.items()
            if source in fields
        }

        reciprocal_received = {
            target: fields.get(source)
            for source, target in VR_RECIPROCAL_RECEIVED_MAP.items()
            if source in fields
        }

        record = {
            "ID": item["ID"],
            "vehicle_registration": {
                **master,
                "undercover": [undercover] if undercover else None,
                "fictitious": [fictitious] if fictitious else None,
                "reciprocal_received": (
                    [reciprocal_received] if reciprocal_received else None
                ),
            },
        }

        records.append(record)

    return {
        "count": len(records),
        "records": records,
    }
