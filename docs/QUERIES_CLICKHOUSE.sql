USE analytics;

-- Orders over time (daily)
SELECT toDate(created_at) AS d, count() AS orders, sum(total_amount) AS revenue
FROM orders
GROUP BY d
ORDER BY d;

-- Sales by status
SELECT status, count() AS orders, sum(total_amount) AS revenue
FROM orders
GROUP BY status
ORDER BY revenue DESC;

-- Top viewed/updated products (proxy via updates)
SELECT name, max(updated_at) AS last_update, any(price) AS price
FROM products
GROUP BY name
ORDER BY last_update DESC
LIMIT 50;

-- Simple conversion proxy (cart checkout_start count)
SELECT toDate(event_ts) AS d, action, count() AS events
FROM cart_events
GROUP BY d, action
ORDER BY d, action;


