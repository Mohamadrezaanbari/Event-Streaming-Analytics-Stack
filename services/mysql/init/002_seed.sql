INSERT INTO products (product_id, name, price, currency, updated_at) VALUES
  (101, 'Widget A', 29.99, 'USD', NOW()),
  (102, 'Widget B', 49.50, 'USD', NOW()),
  (103, 'Gadget X', 99.00, 'USD', NOW())
ON DUPLICATE KEY UPDATE name=VALUES(name), price=VALUES(price), currency=VALUES(currency), updated_at=VALUES(updated_at);

INSERT INTO orders (order_id, user_id, status, total_amount, currency, created_at, updated_at) VALUES
  (10001, 501, 'created', 79.98, 'USD', NOW(), NOW()),
  (10002, 502, 'paid', 49.50, 'USD', NOW(), NOW()),
  (10003, 503, 'shipped', 129.99, 'USD', NOW(), NOW())
ON DUPLICATE KEY UPDATE status=VALUES(status), total_amount=VALUES(total_amount), currency=VALUES(currency), updated_at=VALUES(updated_at);


