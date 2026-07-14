"""NexusMart sample data — used throughout the Python Mastery Handbook."""

CUSTOMERS = [
    {"id": 1, "name": "Alice Chen", "email": "alice@example.com", "country": "US"},
    {"id": 2, "name": "Bob Singh", "email": "bob@example.com", "country": "UK"},
    {"id": 3, "name": "Carol Park", "email": "carol@example.com", "country": "US"},
    {"id": 4, "name": "David Lee", "email": "david@example.com", "country": "IN"},
    {"id": 5, "name": "Eve Martin", "email": "eve@example.com", "country": "DE"},
]

PRODUCTS = [
    {"id": 101, "name": "Laptop Pro 15", "category": "electronics", "price": 1299.99},
    {"id": 102, "name": "Wireless Mouse", "category": "electronics", "price": 29.99},
    {"id": 103, "name": "4K Monitor", "category": "electronics", "price": 449.99},
    {"id": 104, "name": "USB-C Hub", "category": "accessories", "price": 49.99},
]

ORDERS = [
    {"order_id": 1, "customer_id": 1, "product_id": 101, "qty": 1, "unit_price": 1299.99, "status": "completed"},
    {"order_id": 2, "customer_id": 1, "product_id": 102, "qty": 2, "unit_price": 29.99, "status": "completed"},
    {"order_id": 3, "customer_id": 2, "product_id": 103, "qty": 1, "unit_price": 449.99, "status": "completed"},
    {"order_id": 4, "customer_id": 3, "product_id": 101, "qty": 1, "unit_price": 1299.99, "status": "pending"},
    {"order_id": 5, "customer_id": 1, "product_id": 104, "qty": 1, "unit_price": 49.99, "status": "cancelled"},
]
