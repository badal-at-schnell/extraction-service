from fastapi import APIRouter
from typing import Dict, Any, List

router = APIRouter(prefix="/vehicle-registration", tags=["Vehicle Registration"])

# Updated Master FIelds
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
    # "Unladen_Weight": "unladen_weight",      
    # "Type_Vehicle_Use": "type_vehicle_use", 
    # "Year": "year",
    # "Document_Type": "document_type", 
    # "Lien_Holder": "lien_holder", 
    # "Pic": "pic"
}

# Undercover Fields
# VR_UNDERCOVER_MAP = {
#     "Lic_Number": "lic_number", "Vehicle_Identification_Number": "vin", "Registered_Owner": "registered_owner",
#     "Make": "make", "Yr_Mdl": "yr_mdl", "Yr_Sold": "yr_sold", "Cls": "cls", "Type_License": "type_license",
#     "Body_Type_Model": "body_type_model", "Type_Vehicle": "type_vehicle", "Mp": "mp", "Mo": "mo",
#     "Axl": "axl", "Wc": "wc", "Unladen_Weight": "unladen_weight", "Certs_Typed": "certs_typed",
#     "Expiration_Date": "expiration_date", "Date_Issued": "date_issued", "Date_Received": "date_received",
#     "Amount_Paid": "amount_paid", "Use_Tax": "use_tax", "Sticker_Issued": "sticker_issued",
#     "Year": "year", "Document_Type": "document_type", "Lien_Holder": "lien_holder", "Pic": "pic"
# }

# Fictitious Fields
# VR_FICTITIOUS_MAP = {
#     "Lic_Number": "lic_number", "Vehicle_Identification_Number": "vin", "Registered_Owner": "registered_owner",
#     "Make": "make", "Yr_Mdl": "yr_mdl", "Yr_Sold": "yr_sold", "Type_License": "type_license",
#     "Type_Vehicle": "type_vehicle", "Date_Issued": "date_issued", "Expiration_Date": "expiration_date",
#     "Amount_Paid": "amount_paid", "Use_Tax": "use_tax", "Sticker_Issued": "sticker_issued",
#     "Mp": "mp", "Mo": "mo", "Axl": "axl", "Wc": "wc", "Unladen_Weight": "unladen_weight",
#     "Certs_Typed": "certs_typed", "Year": "year", "Document_Type": "document_type",
#     "Lien_Holder": "lien_holder", "Pic": "pic"
# }

# VR_RECIPROCAL_RECEIVED_MAP = {
#     "Registered_Owner": "registered_owner",
#     "Expiration_Date": "expiration_date",
#     "Date_Received": "date_received",
# }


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


@router.post("/extract")
def extract_vehicle_registration(payload: Dict[str, Any]):

    parsed = extract_batch_fields(payload)
    batch_id = parsed["batchId"]
    docs = parsed["documents"]
    results = []

    for doc in docs:
        f = doc["fields"]

        master = {v: f.get(k) for k, v in VR_MASTER_MAP.items() if k in f}
        # undercover = {v: f.get(k) for k, v in VR_UNDERCOVER_MAP.items() if k in f}
        # fictitious = {v: f.get(k) for k, v in VR_FICTITIOUS_MAP.items() if k in f}
        # reciprocal_received = {v: f.get(k) for k, v in VR_RECIPROCAL_RECEIVED_MAP.items() if k in f}

        results.append({
            "documentId": doc["DocumentId"],
            "vehicle_registration": {
                "master": master or None,
                # "undercover": undercover or None,
                # "fictitious": fictitious or None,
                # "reciprocal_received": reciprocal_received or None
            }
        })

    return {
        "batchId": batch_id,
        "count": len(results),
        "records": results
    }
