## Architecture Overview

PrestaShop (MySQL/webhooks) → Redpanda topics (JSON, versioned) → ClickHouse (Kafka engine) → Materialized Views → MergeTree tables → Metabase dashboards.

### Topics
- `prestashop.orders.v1`
- `prestashop.products.v1`
- `prestashop.cart_events.v1`

### Flow
1. Python producer reads MySQL (orders, products), validates JSON schema, publishes to Redpanda.
2. ClickHouse Kafka tables subscribe to topics and expose rows.
3. Materialized views transform and load into partitioned analytical tables.
4. Metabase queries ClickHouse and powers dashboards for business users.

### Ops
- Observability: Redpanda Console, ClickHouse system tables, logs.
- Scalability: increase topic partitions and consumers; shard ClickHouse; add Redpanda brokers.
- Governance: schema versioning with JSON Schema Registry; subject per topic-value.


