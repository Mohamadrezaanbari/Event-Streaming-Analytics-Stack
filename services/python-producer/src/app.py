import os
import time
import random
from typing import Dict, Any

import orjson
import structlog
from tenacity import retry, stop_after_delay, wait_exponential, retry_if_exception_type
from confluent_kafka import SerializingProducer
from confluent_kafka.schema_registry import SchemaRegistryClient
from confluent_kafka.serialization import StringSerializer
from jsonschema import validate, ValidationError

from .config import Settings
from .mysql_reader import PrestashopReader
from .schemas import SchemaLoader


logger = structlog.get_logger()


def _delivery_report(err, msg):
    if err is not None:
        logger.error("delivery_failed", error=str(err), topic=msg.topic(), key=msg.key())
    else:
        logger.info("delivered", topic=msg.topic(), partition=msg.partition(), offset=msg.offset())


def _build_producer(settings: Settings) -> SerializingProducer:
    conf = {
        "bootstrap.servers": settings.rp_brokers,
        "enable.idempotence": True,
        "acks": "all",
        "retries": 5,
        "linger.ms": 5,
        "key.serializer": StringSerializer("utf_8"),
        "value.serializer": lambda v, ctx: orjson.dumps(v),
    }
    return SerializingProducer(conf)


@retry(
    wait=wait_exponential(multiplier=1, min=1, max=10),
    stop=stop_after_delay(60),
    retry=retry_if_exception_type(Exception),
    reraise=True,
)
def _ensure_schema_registry(settings: Settings) -> SchemaRegistryClient:
    client = SchemaRegistryClient({"url": settings.schema_registry_url})
    # A simple call to check connectivity; will raise if not reachable
    client.get_subjects()  # type: ignore[attr-defined]
    return client


def produce_event(
    producer: SerializingProducer,
    topic: str,
    key: str,
    payload: Dict[str, Any],
):
    producer.produce(topic=topic, key=key, value=payload, on_delivery=_delivery_report)


def main():
    settings = Settings.from_env()
    structlog.configure(processors=[structlog.processors.JSONRenderer()])

    logger.info("startup", settings=settings.redacted())

    schema_registry = None
    try:
        schema_registry = _ensure_schema_registry(settings)
        logger.info("schema_registry_ok")
    except Exception as exc:
        logger.warning("schema_registry_unavailable", error=str(exc))

    loader = SchemaLoader(base_dir=os.path.join(os.path.dirname(__file__), "event_schemas"))
    producer = _build_producer(settings)
    reader = PrestashopReader(settings)

    poll_interval = settings.poll_interval_secs

    while True:
        try:
            # 1) Order Created events from MySQL
            orders = reader.fetch_recent_orders()
            order_schema = loader.get_schema("prestashop.orders.v1.json")
            for order in orders:
                payload = loader.order_to_event(order)
                try:
                    validate(instance=payload, schema=order_schema)
                except ValidationError as ve:
                    logger.error("schema_validation_failed", error=str(ve))
                    continue
                key = str(order["order_id"])  # partition by order_id
                produce_event(producer, settings.topic_orders, key, payload)

            # 2) Product Updated events
            products = reader.fetch_recent_products()
            product_schema = loader.get_schema("prestashop.products.v1.json")
            for product in products:
                payload = loader.product_to_event(product)
                try:
                    validate(instance=payload, schema=product_schema)
                except ValidationError as ve:
                    logger.error("schema_validation_failed", error=str(ve))
                    continue
                key = str(product["product_id"])  # partition by product_id
                produce_event(producer, settings.topic_products, key, payload)

            # 3) Cart events (sample generator if not in DB)
            cart_schema = loader.get_schema("prestashop.cart_events.v1.json")
            for _ in range(random.randint(0, 2)):
                payload = loader.synthetic_cart_event()
                validate(instance=payload, schema=cart_schema)
                key = str(payload["cart_id"])  # partition by cart_id
                produce_event(producer, settings.topic_cart, key, payload)

            producer.flush(timeout=5)
            logger.info("iteration_done", orders=len(orders), products=len(products))
        except Exception as exc:
            logger.exception("iteration_failed", error=str(exc))

        time.sleep(poll_interval)


if __name__ == "__main__":
    main()


