# Part 0: Before Python — Your Learning Environment

> **Chapter 0.** Parts 1–25 share the same study pattern: prerequisites → objectives → content → practice → interview → what's next.

> **Who is this for?** This handbook assumes you know basic programming concepts but want to master how Python *actually* works under the hood. You'll need a text editor (like VS Code) and Python 3.12+ installed on your system.

---

## Why This Handbook Exists

### The Problem: Learning Python Without Foundations

Many tutorials teach syntax in isolation:

```python
x = 10
print(x)
```

You can copy that — but you still do not know **what `x` is in memory**, why `b = a` does not copy a list, or why `0.1 + 0.2` is not exactly `0.3`. Those gaps hurt you in interviews and in data pipelines.

### The Solution: Mental Models First

This handbook uses a structured, mechanism-first approach:

| Layer | What you learn |
|-------|----------------|
| **Concept** | Formal definition + wrong vs correct mental model |
| **Mechanism** | How CPython actually behaves |
| **Worked example** | Input → code → execution trace → output |
| **Practice** | Problems you solve in a script |
| **Data engineering** | How the idea appears in ETL, Airflow, Spark |

---

## How to Study This Handbook

1. Read parts **in order**: **0 → 1 → 2 → … → 25**.  
2. **Type every example** — do not only read. Change values and break things on purpose.  
3. Complete **Practice Problems** at the end of each part before moving on.  
4. Use **Part 25** for interview drills and the 30-day plan.  
5. Build the **Part 20** pipeline project before starting Pandas (Part 21 preview).

**Do not skip Part 3** before heavy work with lists and dicts — the reference model is the foundation for everything else.

---

## NexusMart — One Dataset for All Examples

All hands-on examples from **Part 7 onward** use the same fictional online store, **NexusMart**. 

*(Note for LinkedIn readers: You can find the full `nexusmart.py` dataset file linked in the post or GitHub repository associated with this handbook).*

Here is a quick look at the data structure you will be working with:

```python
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
```

### Canonical Facts to Remember:
| Fact | Detail |
|------|--------|
| **No Orders** | David (4) and Eve (5) have not placed any orders. |
| **Carol** | Only has order #4. |
| **Alice** | Has orders #1, #2, and #5. |
| **Pricing** | List price is `PRODUCTS.price`; paid price is `ORDERS.unit_price`. |

You are now ready to begin **Part 1**.
