

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "knowledge_base.json"


def load_knowledge_base():

    """
    Loads question-answer pairs from the JSON knowledge base.
    Validates the data before returning it.
   """
   
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Knowledge base file not found: {DATA_FILE}"
        )
    
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            knowledge_base = json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError(
            "The knowledge base JSON file contains invalid JSON."
        ) from error
    
    if not isinstance(knowledge_base, list):
        raise ValueError(
            "Knowledge base must contain a list of records."
        )
    
    required_fields = [
        "id",
        "category",
        "question",
        "variations",
        "answer"
    ]
    
    seen_ids = set()
    
    for index, item in enumerate(knowledge_base):

        # Each record must be a dictionary
        if not isinstance(item, dict):
            raise ValueError(
                f"Record at position {index} must be an object."
            )
       
        for field in required_fields:

            if field not in item:
                raise ValueError(
                    f"Missing field '{field}' in record {index}."
                )
        
        valid_id = (
            isinstance(item["id"], int)
            and not isinstance(item["id"], bool)
        ) or (
            isinstance(item["id"], str)
            and bool(item["id"].strip())
        )

        if not valid_id:
            raise ValueError(
                f"Invalid ID in record {index}."
            )
        
        text_fields = [
            "category",
            "question",
            "answer"
        ]

        for field in text_fields:

            if (
                not isinstance(item[field], str)
                or not item[field].strip()
            ):
                raise ValueError(
                    f"Invalid {field} in record {index}."
                )
        
        if not isinstance(item["variations"], list):
            raise ValueError(
                f"Variations must be a list in record {index}."
            )
        
        if not all(
            isinstance(variation, str) and variation.strip()
            for variation in item["variations"]
        ):
            raise ValueError(
                f"Invalid variation in record {index}."
            )
        
        record_id = str(item["id"])

        if record_id in seen_ids:
            raise ValueError(
                f"Duplicate question ID found: {item['id']}"
            )

        seen_ids.add(record_id)
    
    return knowledge_base

if __name__ == "__main__":

    data = load_knowledge_base()

    print("Knowledge base loaded successfully!")

    print(
        "Total question-answer pairs:",
        len(data)
    )

    categories = sorted(
        set(item["category"] for item in data)
    )

    print("Categories:", categories)

    print(
        "Total unique IDs:",
        len(set(str(item["id"]) for item in data))
    )
