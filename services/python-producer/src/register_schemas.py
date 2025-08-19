import json
import os
from pathlib import Path
from typing import List

import requests

from .config import Settings


HEADERS = {
    "Content-Type": "application/vnd.schemaregistry.v1+json",
    "Accept": "application/vnd.schemaregistry.v1+json",
}


def find_schema_files(base_dir: str) -> List[Path]:
    p = Path(base_dir)
    return sorted(p.glob("*.json"))


def register_json_schema(registry_url: str, subject: str, schema_path: Path) -> None:
    with open(schema_path, "r", encoding="utf-8") as f:
        schema_obj = json.load(f)
    payload = {
        "schemaType": "JSON",
        "schema": json.dumps(schema_obj, separators=(",", ":")),
    }
    url = f"{registry_url.rstrip('/')}/subjects/{subject}/versions"
    resp = requests.post(url, headers=HEADERS, data=json.dumps(payload))
    if resp.status_code not in (200, 201):
        raise RuntimeError(f"Failed to register {subject}: {resp.status_code} {resp.text}")


def main() -> None:
    settings = Settings.from_env()
    base_dir = os.path.join(os.path.dirname(__file__), "event_schemas")
    files = find_schema_files(base_dir)

    mapping = {
        "prestashop.orders.v1.json": f"{settings.topic_orders}-value",
        "prestashop.products.v1.json": f"{settings.topic_products}-value",
        "prestashop.cart_events.v1.json": f"{settings.topic_cart}-value",
    }
    for file in files:
        subject = mapping.get(file.name)
        if not subject:
            continue
        print(f"Registering schema {file.name} as subject {subject}")
        register_json_schema(settings.schema_registry_url, subject, file)
    print("Schema registration complete")


if __name__ == "__main__":
    main()


