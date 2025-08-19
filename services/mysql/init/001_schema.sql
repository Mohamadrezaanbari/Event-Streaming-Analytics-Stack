CREATE TABLE IF NOT EXISTS orders (
  order_id BIGINT PRIMARY KEY,
  user_id BIGINT,
  status VARCHAR(32),
  total_amount DECIMAL(18,2),
  currency CHAR(3) DEFAULT 'USD',
  created_at DATETIME,
  updated_at DATETIME,
  INDEX idx_orders_updated_at (updated_at)
);

CREATE TABLE IF NOT EXISTS products (
  product_id BIGINT PRIMARY KEY,
  name VARCHAR(255),
  price DECIMAL(18,2),
  currency CHAR(3) DEFAULT 'USD',
  updated_at DATETIME,
  INDEX idx_products_updated_at (updated_at)
);


