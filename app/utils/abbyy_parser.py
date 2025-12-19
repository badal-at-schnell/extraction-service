import json
from typing import Dict, Any


def extract_abbyy_fields(json_text: str) -> Dict[str, Any]:

    data = json.loads(json_text)
    output: Dict[str, Any] = {}

    for document in data.get("Documents", []):
        for section in document.get("Sections", []):
            for field in section.get("Fields", []):
                name = field.get("Name")
                value = field.get("Value")
                if name:
                    output[name] = value
                                                                                                                                                                                                                                                                                                                                                                                                                                                        
    return output
