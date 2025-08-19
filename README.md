# Event Streaming & Analytics Stack (PrestaShop) – Local + Prod Foundation

This repository provides a production‑ready foundation to stream PrestaShop events to Redpanda (Kafka‑compatible), ingest into ClickHouse for analytics, and visualize via Metabase.

Components:
- Redpanda + Schema Registry + Console
- MySQL (sample PrestaShop‑like tables: orders, products)
- Python 3.11.5 Producer (reads MySQL, validates JSON schemas, publishes to Redpanda)
- ClickHouse (Kafka engine → Materialized Views → MergeTree tables)
- Metabase (ClickHouse JDBC driver)

## Quickstart (Local)

1. Prerequisites: Docker Desktop, Git
2. Start stack:
```
docker compose up -d --build
```
3. URLs:
- Redpanda Console: http://localhost:8080
- Schema Registry: http://localhost:8081
- ClickHouse UI: http://localhost:8123/play
- Metabase: http://localhost:3000

4. Verify ingestion in ClickHouse:
```
-- in the Play UI
SELECT count() FROM orders;
SELECT count() FROM products;
SELECT count() FROM cart_events;
```

## Topics and Schemas
- `prestashop.orders.v1`: order_created events
- `prestashop.products.v1`: product_updated events
- `prestashop.cart_events.v1`: cart_event synthetic events

JSON Schemas live under `services/python-producer/src/event_schemas/` and are enforced in the producer before publishing.

## Adding a New Event
1. Create a JSON schema file under `src/event_schemas/` (versioned, e.g., `prestashop.<domain>.v2.json`).
2. Extend `schemas.py` to build payloads from source rows.
3. Update `docker-compose.yml` topics if needed.
4. Add ClickHouse Kafka table + MergeTree table + Materialized View in `services/clickhouse/init/`.
5. Rebuild/restart services.

## Environment Variables
Producer:
- `RP_BROKERS` (default `redpanda:9092`)
- `SCHEMA_REGISTRY_URL` (default `http://redpanda:8081`)
- `PRESTASHOP_MYSQL_HOST`/`PORT`/`DB`/`USER`/`PASSWORD`
- `TOPIC_ORDERS`/`TOPIC_PRODUCTS`/`TOPIC_CART`
- `POLL_INTERVAL_SECS` (default 20)

## Production on GCP VM (Outline)
1. Provision Ubuntu LTS VM, attach persistent disk, open required ports (Kafka/Schema/HTTP).
2. Install Docker + Compose Plugin. Create a private network security group.
3. Use a copy of this repo; configure `.env` for prod values, secrets via Docker secrets/manager.
4. Enable TLS for Schema Registry/Console behind an Nginx reverse proxy with Let's Encrypt.
5. Scale Redpanda nodes to 3 for HA; set partitions/replication accordingly.
6. Configure Prometheus/Grafana for metrics and alerts (lag, error rate, disk usage).

## Data Modeling Notes (ClickHouse)
- Denormalized tables for top queries; partition monthly; `ORDER BY` keys used in filters.
- Use `LowCardinality` for status/action; numeric types for measures; `Decimal(18,2)` for currency.
- Add TTLs/archiving if data grows quickly.

## Metabase
- On first launch, create admin user and add ClickHouse database: host `clickhouse`, port `8123`.
- Build dashboards: Orders over time, Sales by status, Product views, Conversion funnel.

## Development
- Python 3.11.5; dependencies in `services/python-producer/requirements.txt`.
- To run producer locally against Docker services, use the container in Compose.


