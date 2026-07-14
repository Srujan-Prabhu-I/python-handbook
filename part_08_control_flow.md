# Part 8: Control Flow

> **After Part 7** you can store and look up data. Here you **branch** — decide which code runs based on conditions, route API events, and keep service logic flat and readable.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Truthy and falsy values | 4 |
| `and` / `or` short-circuit (return operands) | 5 |
| Dict/list access; `in` on collections | 7 |

**Not in this chapter:** `for` / `while` loops (**9**), exception handling (**13**), pattern matching on custom classes beyond basics.

---

## Learning Objectives

1. Write **`if` / `elif` / `else`** using Pythonic truthiness checks  
2. Apply **guard clauses** instead of deep nesting in ETL functions  
3. Use **short-circuit** evaluation for safe navigation on nested dicts  
4. Route structured records with **`match-case`** (Python 3.10+)  
5. Classify NexusMart orders by `status` and validate amounts before load  

---

## 8.1 Conditional Statements

### Formal Definition

**Conditional statements** evaluate expressions as booleans and execute exactly one corresponding block. Python uses **indentation** (four spaces by convention) to define blocks — not braces.

### Mental Models

> 💡 **Initial intuition:**  
> "If the condition is true, run this block."

> ⚠ **Wrong mental model:**  
> "`if` only accepts `True` or `False` — I must write `if x == True`."

> ✅ **Correct mental model:**  
> "`if` calls **`bool()`** on the expression. Any object can be truthy or falsy. Write `if items:` not `if len(items) > 0:` unless you specifically need to distinguish empty from `None`."

### Syntax

```python
if condition:
    # Runs when condition is truthy
    pass
elif other_condition:
    # Runs when previous branches were falsy and this is truthy
    pass
else:
    # Runs when all above were falsy
    pass
```

---

## 8.2 Truthy and Falsy Values

### Complete Falsy Table

| Falsy | Truthy (examples) |
|-------|-------------------|
| `False` | `True` |
| `0`, `0.0`, `0j` | Any other number |
| `""`, `b""` | Non-empty str/bytes |
| `[]`, `()`, `{}`, `set()` | Non-empty collections |
| `range(0)` | `range(1)`, `range(10)` |
| `None` | Most other objects |
| `__bool__` → False | `__bool__` → True |
| `__len__` → 0 | `__len__` > 0 |

```python
# Pythonic checks
if users:
    process(users)

if not errors:
    commit()

if name:                    # False for None AND ""
    greet(name)

# Explicit None check (different from falsy!)
if value is not None:       # 0 and "" are allowed
    use(value)
```

### Worked Example: Validate NexusMart Order Before Load

#### Input

```python
order = {"order_id": 2, "customer_id": 1, "qty": 2, "unit_price": 29.99, "status": "completed"}
```

#### Code

```python
def validate_order(order):
    if order is None:
        return False, "missing order"
    if not isinstance(order.get("qty"), int) or order["qty"] <= 0:
        return False, "invalid qty"
    if not isinstance(order.get("unit_price"), (int, float)) or order["unit_price"] < 0:
        return False, "invalid unit_price"
    if order.get("status") not in ("completed", "pending", "cancelled"):
        return False, "unknown status"
    return True, None

ok, err = validate_order(order)
```

#### Execution Trace

```
order is None? → False
qty int and > 0? → 2 > 0 → True
unit_price numeric and >= 0? → True
status in allowed set? → "completed" → True
return (True, None)
```

#### Output

```python
ok is True
err is None
```

---

## 8.3 Short-Circuit Evaluation in Conditions

### Formal Definition

For `A and B`, if `A` is falsy, **`B` is not evaluated**. For `A or B`, if `A` is truthy, **`B` is not evaluated**.

### Mental Models

> ⚠ **Wrong:** "`and` always returns True or False."  
> ✅ **Correct:** "`and` / `or` return **operands** (see Part 5). In `if`, only truthiness matters."

```python
# Safe nested access — never calls .get if data is falsy
if data and data.get("batch") and data["batch"].get("id"):
    process_batch(data["batch"]["id"])

# Default with or — beware: 0 is falsy!
count = user_count or 10          # BUG if 0 is valid
count = user_count if user_count is not None else 10

# Chained comparisons (no and needed)
if 0 < amount < 1_000_000:
    accept(amount)
```

---

## 8.4 Guard Clauses (Early Returns)

### Why Guard Clauses Matter in Pipelines

Data engineering functions receive **dirty input**. Nested `if` trees hide the happy path. **Guard clauses** validate and return early so the main logic stays flat.

### Worked Example: Process Order (Refactor)

#### ❌ Deep nesting

```python
def process_order(order):
    if order is not None:
        if order["status"] == "completed":
            if order["qty"] > 0:
                return order["qty"] * order["unit_price"]
    return None
```

#### ✅ Guard clauses

```python
def process_order(order):
    if order is None:
        return None
    if order["status"] != "completed":
        return None
    if order["qty"] <= 0:
        return None
    return order["qty"] * order["unit_price"]
```

#### Execution Trace (`order` = cancelled order 5)

```
order is None? → False
status != "completed"? → "cancelled" → True → return None immediately
(line total never computed)
```

---

## 8.5 `match-case` (Python 3.10+)

### Formal Definition

**Structural pattern matching** compares a value against **patterns** — literals, sequences, mappings, and class patterns — and runs the first matching `case` block.

### Mental Models

> 💡 **Initial intuition:** "Switch on steroids."

> ⚠ **Wrong:** "`match` is just `if/elif` with different syntax — always use it."

> ✅ **Correct:** "Use `match` when you **destructure** dicts/tuples and route on **shape + values**. Use `if/elif` for simple numeric/string comparisons."

### Basic Routing

```python
def handle_command(command: str) -> str:
    match command:
        case "quit":
            return "Exiting..."
        case "help":
            return "Commands: quit, help, status"
        case "status":
            return "System OK"
        case _:                    # wildcard
            return f"Unknown: {command}"
```

### Dict Patterns (Pipeline Events)

```python
def route_event(event: dict) -> str:
    match event:
        case {"event": "file_arrived", "path": str(path), "format": "csv"}:
            return f"ingest_csv:{path}"
        case {"event": "file_arrived", "path": str(path), "format": "json"}:
            return f"ingest_json:{path}"
        case {"event": "error", "severity": "critical", "message": str(msg)}:
            return f"page_oncall:{msg}"
        case {"event": "error", "message": str(msg)}:
            return f"log_error:{msg}"
        case {"event": "heartbeat"}:
            return "touch_health_check"
        case _:
            return f"unhandled:{event}"
```

### Worked Example: NexusMart Order Status

#### Input

```python
orders = [
    {"order_id": 1, "status": "completed", "qty": 1, "unit_price": 1299.99},
    {"order_id": 4, "status": "pending", "qty": 1, "unit_price": 1299.99},
    {"order_id": 5, "status": "cancelled", "qty": 1, "unit_price": 49.99},
]
```

#### Code

```python
def classify_order(order: dict) -> str:
    match order:
        case {"status": "completed", "qty": qty, "unit_price": price} if qty * price > 1000:
            return "high_value_completed"
        case {"status": "completed"}:
            return "completed"
        case {"status": "pending"}:
            return "awaiting_fulfillment"
        case {"status": "cancelled"}:
            return "excluded_from_revenue"
        case _:
            return "unknown"

for o in orders:
    print(o["order_id"], classify_order(o))
```

#### Output

```
1 high_value_completed
4 awaiting_fulfillment
5 excluded_from_revenue
```

### Sequence Patterns

```python
def describe_point(point):
    match point:
        case (0, 0):
            return "origin"
        case (x, 0):
            return f"on x-axis at {x}"
        case (0, y):
            return f"on y-axis at {y}"
        case (x, y):
            return f"point ({x}, {y})"
```

---

## 8.6 Conditional Expressions (Ternary)

### Syntax

```python
status = "active" if user.verified else "pending"
amount = float(raw) if raw else 0.0
label = value.strip() if isinstance(value, str) else str(value)
```

Use for **simple** one-line choices. For multiple branches, prefer `if/elif` or `match`.

---

## 8.7 Combining Control Flow with Collections (Preview)

You will use loops in **Part 9**; control flow often filters inside them:

```python
completed_revenue = 0.0
for order in ORDERS:
    if order["status"] != "completed":
        continue
    completed_revenue += order["qty"] * order["unit_price"]
```

`continue` skips to the next iteration; `break` exits the loop; `for-else` runs `else` only if no `break` occurred (**Part 9**).

---

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| `if x == True` | Use `if x:` or `if x is True` only when required |
| `if len(items) > 0` | Use `if items:` |
| `or` for defaults when `0` is valid | Use `if x is not None` |
| Deep nesting in validators | Guard clauses + early return |
| `match` without `_` case | Always handle fall-through for unexpected shapes |

---

## Key Takeaways

1. **`if`** tests truthiness — know all falsy values.  
2. **Short-circuit** enables safe `if data and data.get("k")`.  
3. **Guard clauses** keep ETL functions readable.  
4. **`match-case`** destructures dicts/events cleanly (3.10+).  
5. **`is not None`** differs from **falsy** checks.  

---

## Revision Checklist

- [ ] List all falsy values without looking  
- [ ] Refactor a nested 4-level `if` into guard clauses  
- [ ] Write a `match` that routes three NexusMart order statuses  
- [ ] Explain when `if value is not None` beats `if value`  
- [ ] Use chained comparison `18 <= age < 65`  

---

## Practice Problems

1. Write `is_valid_email(s)` using truthiness and `in` for `@`.  
2. Classify NexusMart customers as `has_orders` / `no_orders` using only control flow (no sets yet).  
3. Refactor a 30-line nested validator into guard clauses (< 15 lines).  
4. `match` on `{"severity": "warning"|"error", "code": int}` — route to log levels.  
5. Fix: `threshold = config.get("min") or 100` when `min` can be `0`.  

---

## Interview Questions

**Beginner:** Difference between `if not x` and `if x is None`? — First any falsy; second only None.  

**Intermediate:** What is short-circuit evaluation? Give a safe dict access example.  

**Advanced:** When prefer `match` over `if/elif`? — Destructuring dicts/tuples; multiple shapes; readability for event routers.  

---

## Professional Notes

- Validate at **boundaries** (file read, API response) with guards; trust less downstream.  
- Prefer **explicit** status enums/strings over magic numbers in pipelines.  
- Log **why** a record was skipped when guard clauses reject it.  
- Keep **happy path** at the bottom of the function after guards.  

---

## What's Next

**Part 9: Loops and Iteration** — `for`, `enumerate`, `zip`, batch processing, and the iterator protocol behind every loop.

---

*Previous: [Part 7 — Collections and Data Structures](part_07_collections_data_structures.md) | Next: [Part 9 — Loops and Iteration](part_09_loops_iteration.md)*
