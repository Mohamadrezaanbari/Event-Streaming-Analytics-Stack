from __future__ import annotations

import pymysql
from pymysql.cursors import DictCursor
from .config import Settings


class PrestashopReader:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def _connect(self):
        return pymysql.connect(
            host=self._settings.mysql_host,
            port=self._settings.mysql_port,
            user=self._settings.mysql_user,
            password=self._settings.mysql_password,
            db=self._settings.mysql_db,
            cursorclass=DictCursor,
            autocommit=True,
        )

    def fetch_recent_orders(self, minutes: int = 10):
        sql = (
            """
            SELECT order_id, user_id, status, total_amount, currency, created_at, updated_at
            FROM orders
            WHERE updated_at >= (NOW() - INTERVAL %s MINUTE)
            ORDER BY updated_at DESC
            LIMIT 500
            """
        )
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (minutes,))
                return cur.fetchall()

    def fetch_recent_products(self, minutes: int = 10):
        sql = (
            """
            SELECT product_id, name, price, currency, updated_at
            FROM products
            WHERE updated_at >= (NOW() - INTERVAL %s MINUTE)
            ORDER BY updated_at DESC
            LIMIT 500
            """
        )
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (minutes,))
                return cur.fetchall()


