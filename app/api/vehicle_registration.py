from fastapi import APIRouter
from typing import Dict, Any, List

router = APIRouter(prefix="/vehicle-registration", tags=["Vehicle Registration"])

# Updated Master Fields
VR_MASTER_MAP = {
    "Vehicle_Identification_Number": "Vehicle_Identification_Number",
    "Lic_Number": "Lic_Number",
    "Amount_Paid": "Amount_Paid",
    "Axl": "Axl",
    "Body_Type_Model": "Body_Type_Model",
    "Cc_Alco": "Cc_Alco",
    "Certs_Typed": "Certs_Typed",
    "Date_Issued": "Date_Issued",
    "Date_Received": "Date_Received",
    "Expiration_Date": "Expiration_Date",
    "Registered_Owner": "Registered_Owner",
    "Sticker_Issued": "Sticker_Issued",
    "Type_License": "Type_License",
    "Type_Vehicle": "Type_Vehicle",
    "Yr_Mdl": "Yr_Mdl",
    "Yr_Sold": "Yr_Sold",
    "Cls": "Cls",
    "Use_Tax": "Use_Tax",
    "Wc": "Wc",
    "Make": "Make",
    "Mo": "Mo",
    "Mp": "Mp",
}

# Undercover Fields
VR_UNDERCOVER_MAP = {
    "Vehicle_Identification_Number": "Vehicle_Identification_Number",
    "Lic_Number": "Lic_Number",
    "Amount_Paid": "Amount_Paid",
    "Axl": "Axl",
    "Body_Type_Model": "Body_Type_Model",
    "Cc_Alco": "Cc_Alco",
    "Certs_Typed": "Certs_Typed",
    "Date_Issued": "Date_Issued",
    "Date_Received": "Date_Received",
    "Expiration_Date": "Expiration_Date",
    "Registered_Owner": "Registered_Owner",
    "Sticker_Issued": "Sticker_Issued",
    "Type_License": "Type_License",
    "Type_Vehicle": "Type_Vehicle",
    "Yr_Mdl": "Yr_Mdl",
    "Yr_Sold": "Yr_Sold",
    "Cls": "Cls",
    "Use_Tax": "Use_Tax",
    "Wc": "Wc",
    "Make": "Make",
    "Mo": "Mo",
    "Mp": "Mp",
}


def extract_batch_fields(payload: Dict[str, Any]):
    data = payload.get("data") or payload
    batch_id = data.get("BatchId")
    docs = []

    for doc in data.get("Documents", []):
        collected = {}
        for section in doc.get("Sections", []):
            for field in section.get("Fields", []):
                if field.get("Name"):
                    collected[field["Name"]] = field.get("Value")

        docs.append({"DocumentId": doc.get("DocumentId"), "fields": collected})

    return {"batchId": batch_id, "documents": docs}


def is_undercover_license(lic_number: str) -> bool:
    return bool(lic_number and len(lic_number) > 1 and lic_number[1] == "Q")


@router.post("/extract")
def extract_vehicle_registration(payload: Dict[str, Any]):

    parsed = extract_batch_fields(payload)
    batch_id = parsed["batchId"]
    docs = parsed["documents"]
    results = []

    for doc in docs:
        f = doc["fields"]

        lic_number = f.get("Lic_Number")

        if is_undercover_license(lic_number):
            undercover = {v: f.get(k) for k, v in VR_UNDERCOVER_MAP.items() if k in f}

            results.append({
                "documentId": doc["DocumentId"],
                "vehicle_registration": {
                    "undercover": undercover or None,
                    "master": None
                }
            })
        else:
            master = {v: f.get(k) for k, v in VR_MASTER_MAP.items() if k in f}

            results.append({
                "documentId": doc["DocumentId"],
                "vehicle_registration": {
                    "master": master or None,
                    "undercover": None
                }
            })

    return {
        "batchId": batch_id,
        "count": len(results),
        "records": results
    }
