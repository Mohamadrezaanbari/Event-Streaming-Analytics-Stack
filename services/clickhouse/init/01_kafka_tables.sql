-- Kafka engine tables to read from Redpanda topics

CREATE TABLE IF NOT EXISTS kafka_orders
(
    `event_type` String,
    `event_version` String,
    `order_id` String,
    `user_id` String,
    `status` LowCardinality(String),
    `total_amount` Float64,
    `currency` FixedString(3),
    `created_at` String,
    `updated_at` String
)
ENGINE = Kafka
SETTINGS kafka_broker_list = 'redpanda:9092',
         kafka_topic_list = 'prestashop.orders.v1',
         kafka_group_name = 'ch_orders_consumer',
         kafka_format = 'JSONEachRow',
         kafka_num_consumers = 1;

CREATE TABLE IF NOT EXISTS kafka_products
(
    `event_type` String,
    `event_version` String,
    `product_id` String,
    `name` String,
    `price` Float64,
    `currency` FixedString(3),
    `updated_at` String
)
ENGINE = Kafka
SETTINGS kafka_broker_list = 'redpanda:9092',
         kafka_topic_list = 'prestashop.products.v1',
         kafka_group_name = 'ch_products_consumer',
         kafka_format = 'JSONEachRow',
         kafka_num_consumers = 1;

CREATE TABLE IF NOT EXISTS kafka_cart_events
(
    `event_type` String,
    `event_version` String,
    `cart_id` String,
    `user_id` String,
    `product_id` String,
    `quantity` Int32,
    `price` Float64,
    `currency` FixedString(3),
    `action` LowCardinality(String),
    `event_ts` String
)
ENGINE = Kafka
SETTINGS kafka_broker_list = 'redpanda:9092',
         kafka_topic_list = 'prestashop.cart_events.v1',
         kafka_group_name = 'ch_cart_consumer',
         kafka_format = 'JSONEachRow',
         kafka_num_consumers = 1;


