from typing import List, Dict, Any
from app.utils.abbyy_parser import extract_abbyy_fields


def process_rows(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    completed = []

    for row in rows:
        if row.get("Status") != "Completed":
            continue
        
        json_text = row.get("JsonText")
        if not json_text:
            continue

        fields = extract_abbyy_fields(json_text)

        completed.append({
            "ID": row.get("ID"),
            "fields": fields
        })

    return completed
