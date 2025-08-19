-- Destination analytical tables

CREATE TABLE IF NOT EXISTS orders
(
    order_id String,
    user_id String,
    status LowCardinality(String),
    total_amount Decimal(18, 2),
    currency FixedString(3),
    created_at DateTime,
    updated_at DateTime
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(created_at)
ORDER BY (order_id, created_at);

CREATE TABLE IF NOT EXISTS products
(
    product_id String,
    name String,
    price Decimal(18, 2),
    currency FixedString(3),
    updated_at DateTime
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(updated_at)
ORDER BY (product_id, updated_at);

CREATE TABLE IF NOT EXISTS cart_events
(
    cart_id String,
    user_id String,
    product_id String,
    quantity Int32,
    price Decimal(18, 2),
    currency FixedString(3),
    action LowCardinality(String),
    event_ts DateTime
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(event_ts)
ORDER BY (cart_id, event_ts);


