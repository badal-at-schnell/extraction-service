from fastapi import APIRouter
from typing import Dict, Any
from app.utils.row_processor import process_rows

router = APIRouter(prefix="/driver-license", tags=["Driver License"])

DL_FIELD_MAP = {
    "TLN": "tln",
    "TFN": "tfn",
    "TN_DL": "tdl",
    "FN_DL": "fdl",
    "FLN": "fln",
    "FFN": "ffn",
    "Agency": "agency",
    "Date_Issued": "date_issued",
    "Contact": "contact"
}


@router.post("/extract")
def extract_driver_license(payload: Dict[str, Any]):
    rows = payload.get("ListData", {}).get("Row", [])
    processed = process_rows(rows)

    results = []

    for item in processed:
        fields = item["fields"]

        dl = {
            target: fields.get(source)
            for source, target in DL_FIELD_MAP.items()
            if source in fields
        }

        contact = dl.pop("contact", None)

        results.append({
            "ID": item["ID"],
            "driver_license": dl,
            "contact": {"contact": contact} if contact else None
        })

    return {"count": len(results), "records": results}
