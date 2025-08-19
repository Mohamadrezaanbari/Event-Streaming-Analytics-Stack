import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    rp_brokers: str
    schema_registry_url: str

    mysql_host: str
    mysql_port: int
    mysql_db: str
    mysql_user: str
    mysql_password: str

    topic_orders: str
    topic_products: str
    topic_cart: str

    poll_interval_secs: int

    @staticmethod
    def from_env() -> "Settings":
        return Settings(
            rp_brokers=os.getenv("RP_BROKERS", "redpanda:9092"),
            schema_registry_url=os.getenv("SCHEMA_REGISTRY_URL", "http://redpanda:8081"),
            mysql_host=os.getenv("PRESTASHOP_MYSQL_HOST", "mysql"),
            mysql_port=int(os.getenv("PRESTASHOP_MYSQL_PORT", "3306")),
            mysql_db=os.getenv("PRESTASHOP_MYSQL_DB", "prestashop"),
            mysql_user=os.getenv("PRESTASHOP_MYSQL_USER", "prestashop"),
            mysql_password=os.getenv("PRESTASHOP_MYSQL_PASSWORD", "prestashop"),
            topic_orders=os.getenv("TOPIC_ORDERS", "prestashop.orders.v1"),
            topic_products=os.getenv("TOPIC_PRODUCTS", "prestashop.products.v1"),
            topic_cart=os.getenv("TOPIC_CART", "prestashop.cart_events.v1"),
            poll_interval_secs=int(os.getenv("POLL_INTERVAL_SECS", "20")),
        )

    def redacted(self) -> dict:
        return {
            "rp_brokers": self.rp_brokers,
            "schema_registry_url": self.schema_registry_url,
            "mysql_host": self.mysql_host,
            "mysql_port": self.mysql_port,
            "mysql_db": self.mysql_db,
            "mysql_user": self.mysql_user,
            "mysql_password": "***",
            "topic_orders": self.topic_orders,
            "topic_products": self.topic_products,
            "topic_cart": self.topic_cart,
            "poll_interval_secs": self.poll_interval_secs,
        }


