-- Materialized views to load from Kafka engine into MergeTree tables

CREATE MATERIALIZED VIEW IF NOT EXISTS mv_orders
TO orders AS
SELECT
    order_id,
    user_id,
    status,
    toDecimal64(total_amount, 2) AS total_amount,
    currency,
    parseDateTimeBestEffort(created_at) AS created_at,
    parseDateTimeBestEffort(updated_at) AS updated_at
FROM kafka_orders;

CREATE MATERIALIZED VIEW IF NOT EXISTS mv_products
TO products AS
SELECT
    product_id,
    name,
    toDecimal64(price, 2) AS price,
    currency,
    parseDateTimeBestEffort(updated_at) AS updated_at
FROM kafka_products;

CREATE MATERIALIZED VIEW IF NOT EXISTS mv_cart_events
TO cart_events AS
SELECT
    cart_id,
    user_id,
    product_id,
    quantity,
    toDecimal64(price, 2) AS price,
    currency,
    action,
    parseDateTimeBestEffort(event_ts) AS event_ts
FROM kafka_cart_events;


