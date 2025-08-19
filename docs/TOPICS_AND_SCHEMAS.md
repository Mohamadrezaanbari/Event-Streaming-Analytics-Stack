## Topic Strategy and Schema Governance

Naming: `prestashop.<entity>.<event>.v<version>` or simplified `prestashop.<entity>.v<version>`

Examples:
- `prestashop.orders.v1` (event_type: order_created)
- `prestashop.products.v1` (event_type: product_updated)
- `prestashop.cart_events.v1` (event_type: cart_event)

Partition keys:
- Orders: `order_id`
- Products: `product_id`
- Cart events: `cart_id`

Retention:
- Events: 7–14 days time-based retention
- Change-logs: compaction when needed

Schema registry:
- JSON Schema type, subject per topic-value (e.g., `prestashop.orders.v1-value`)
- Backward-compatible changes: add optional fields, avoid removals or requiredness changes

Validation:
- Enforced client-side in producer; optional broker‑side with registry checks


