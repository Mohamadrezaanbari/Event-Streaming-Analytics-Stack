import json
import os
import random
import time
from typing import Dict, Any


class SchemaLoader:
    def __init__(self, base_dir: str) -> None:
        self._base_dir = base_dir
        self._cache: Dict[str, Dict[str, Any]] = {}

    def get_schema(self, filename: str) -> Dict[str, Any]:
        if filename in self._cache:
            return self._cache[filename]
        path = os.path.join(self._base_dir, filename)
        with open(path, "r", encoding="utf-8") as f:
            schema = json.load(f)
            self._cache[filename] = schema
            return schema

    def order_to_event(self, row: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "event_type": "order_created",
            "event_version": "v1",
            "order_id": str(row["order_id"]),
            "user_id": str(row.get("user_id", "")),
            "status": row.get("status", "unknown"),
            "total_amount": float(row.get("total_amount", 0)),
            "currency": row.get("currency", "USD"),
            "created_at": self._format_dt(row.get("created_at")),
            "updated_at": self._format_dt(row.get("updated_at")),
        }

    def product_to_event(self, row: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "event_type": "product_updated",
            "event_version": "v1",
            "product_id": str(row["product_id"]),
            "name": row.get("name", ""),
            "price": float(row.get("price", 0)),
            "currency": row.get("currency", "USD"),
            "updated_at": self._format_dt(row.get("updated_at")),
        }

    def synthetic_cart_event(self) -> Dict[str, Any]:
        action = random.choice(["add", "remove", "checkout_start"])
        return {
            "event_type": "cart_event",
            "event_version": "v1",
            "cart_id": str(random.randint(1000, 9999)),
            "user_id": str(random.randint(100, 999)),
            "product_id": str(random.randint(10, 99)),
            "quantity": random.randint(1, 3),
            "price": round(random.uniform(5, 250), 2),
            "currency": "USD",
            "action": action,
            "event_ts": self._format_ts(time.time()),
        }

    @staticmethod
    def _format_dt(dt) -> str:
        # MySQL returns datetime; ClickHouse can parse ISO8601
        if dt is None:
            return None  # type: ignore[return-value]
        return dt.strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def _format_ts(ts: float) -> str:
        return time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(ts))


