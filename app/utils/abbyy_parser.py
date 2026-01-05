# app/utils/abbyy_parser.py

def extract_batch_fields(data: dict):
    """
    Extract all field Name:Value pairs from any ABBYY batch JSON structure.
    Supports:
        data.BatchId + data.Documents
        batchId + documents
    """

    # Support both key styles
    batch_id = (
        data.get("data", {}).get("BatchId") or
        data.get("BatchId") or
        data.get("batchId")
    )

    documents = (
        data.get("data", {}).get("Documents") or
        data.get("Documents") or
        data.get("documents") or
        []
    )

    result = {
        "batchId": batch_id,
        "records": [],
        "count": 0
    }

    for document in documents:
        record = {}
        sections = document.get("Sections") or document.get("sections") or []

        for section in sections:
            fields = section.get("Fields") or section.get("fields") or []

            for field in fields:
                name = field.get("Name") or field.get("name")
                value = field.get("Value") or field.get("value")

                if name:
                    record[name] = value

        if record:
            result["records"].append(record)

    result["count"] = len(result["records"])
    return result
