from fastapi import APIRouter
from typing import Dict, Any, List, Optional

router = APIRouter(prefix="/driver-license", tags=["Driver License"])

# Full DL_FIELD_MAP
DL_FIELD_MAP = {
    "TLN": "TLN",
    "TFN": "TFN",
    "TN": "TN",
    "TN_DL": "TN_DL",
    "FN": "FN",
    "FN_DL": "FN_DL",
    "FLN": "FLN",
    "FFN": "FFN",
    "Agency": "Agency",
    "Date_Issued": "Date_Issued",
    "Expiration_Date": "Expiration",
    "Contact": "Contact",
    "Address": "Address",
    "ApprovalStatus": "ApprovalStatus",
    "OriginalRecordID": "OriginalRecordID",
    # "Date_Received": "ReceivedDate",
    # "IssuedDate": "DateIssued",
    # "IssueDate": "IssueDate",
    # "ExpirationDate": "ExpDate",
    # "Expires": "Expires",
    # "CurrentDate": "Date",
    # "Expired": "Expired",
    # "Expires": "Expires", 
    # "DocumentType": "DocumentType",
    # "TrackingNo": "TrackingNo",
    # "Class1": "Class1",
    # "Class2": "Class2",
    # "Restrictions": "Restr",
    # "Restr": "Restr",
    # "Comment1": "Comment1",
    # "Comment2": "Comment2",
    # "NameLine1": "NameLine1",
    # "NameLine2": "NameLine2",
    # "Endorse": "Endorse",
    # "Address": "Address",
    # "City": "City",
    # "State": "State",
    # "Zip": "Zip",
    # "CaptureOfficeId": "CaptureOfficeId",
    # "ApplicationOfficeId": "ApplicationOfficeId",
    # "Sex": "Sex",
    # "Eyes": "Eyes",
    # "Hair": "Hair",
    # "Weight": "Weight",
    # "HeightFt": "HeightFt",
    # "HeightIn": "HeightIn",
    # "DOB": "DOB",
    # "SSNo": "SSNo",
    # "LicenseNo": "LicenseNo",
    # "ExpDate": "ExpDate",
    # "Date": "Date",
    # "EmpID": "EmpID",
    # "PhotoDate": "PhotoDate",
    # "ApplicationDate": "ApplicationDate",
    # "FeeDueYear": "FeeDueYear",
    # "LREID": "LREID",
    # "PhotoOffice": "PhotoOffice",
    # "CashierSequenceNo": "CashierSequenceNo",
    # "PhotoRequired": "PhotoRequired",
    # "FingerprintRequired": "FingerprintRequired",
    # "DonorIndicator": "DonorIndicator",
    # "FEDLimitsApply": "FEDLimitsApply",
    # "TechID": "TechID",
    # "OriginalRecordID": "OriginalRecordID",
    # "ApprovalStatus": "ApprovalStatus",
}


def extract_driver_license_fields(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    Flatten JSON from ABBYY-like structure:
    { Documents: [ { Sections: [ { Fields: [ {Name, Value} ] } ] } ] }
    """
    data = payload.get("data") or payload
    batch_id = data.get("BatchId")
    documents = []

    for doc in data.get("Documents", []):
        collected: Dict[str, Optional[str]] = {}

        for section in doc.get("Sections", []):
            for field in section.get("Fields", []):
                if field.get("Name"):
                    collected[field["Name"]] = field.get("Value")

        documents.append({
            "DocumentId": doc.get("DocumentId"),
            "fields": collected
        })

    return {"batchId": batch_id, "documents": documents}


@router.post("/extract")
def extract_driver_license(payload: Dict[str, Any]):
    parsed = extract_driver_license_fields(payload)
    batch_id = parsed["batchId"]
    documents = parsed["documents"]

    results: List[Dict[str, Any]] = []

    for doc in documents:
        fields = doc["fields"]

        # Map fields according to DL_FIELD_MAP
        mapped = {v: fields.get(k) for k, v in DL_FIELD_MAP.items() if k in fields}

        # Extract contact correctly (case-sensitive)
        # contact = mapped.pop("Contact", None)

        results.append({
            "documentId": doc["DocumentId"],
            "driver_license": mapped,
            # "contact": contact
        })

    return {
        "batchId": batch_id,
        "count": len(results),
        "records": results
    }
