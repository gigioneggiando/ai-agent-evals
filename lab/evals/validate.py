import json
from pathlib import Path

from jsonschema import Draft202012Validator

DIRECTORY = Path(__file__).parent

def main():
    dataset = json.loads((DIRECTORY / "dataset.json").read_text(encoding="utf-8"))
    schema = json.loads((DIRECTORY / "dataset.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(dataset)
    ids = [case["id"] for case in dataset["cases"]]
    if len(set(ids)) != len(ids):
        raise SystemExit("Dataset contains duplicate case IDs")
    print(f"Validated {len(ids)} unique synthetic cases")

if __name__ == "__main__":
    main()
