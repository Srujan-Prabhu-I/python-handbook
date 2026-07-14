# Practice Solutions — Python Mastery Handbook

> Attempt every problem **without** this file first. Solutions are reference implementations.

**Setup:** Run from the handbook directory so `from nexusmart import ...` works.

---

## Part 1

```python
# 3. Pythonic loop
items = [1, 2, 3]
doubled = [x * 2 for x in items if x > 0]
```

---

## Part 2

```python
import dis
f = lambda x: x * 2
dis.dis(f)
# EAFP
try:
    data = obj.read()
except AttributeError:
    raise TypeError("file-like object required")
```

---

## Part 4

```python
import math
from decimal import Decimal
print(0.1 + 0.2)
print(math.isclose(0.1 + 0.2, 0.3))
print(Decimal("0.1") + Decimal("0.2"))
```

---

## Part 5

```python
print(-7 // 2, -7 % 2)   # -4, 1
print(0 or "" or "hello")  # hello
print(1 or 2 or 3)         # 1
```

---

## Part 6

```python
import re
s = "NexusMart 🐍"
b = s.encode("utf-8")
print(len(s), len(b))
pat = re.compile(r"(?P<level>\w+) (?P<date>\d{4}-\d{2}-\d{2})")
```

---

## Part 0

```python
import sys
print(sys.version)

from nexusmart import CUSTOMERS
for c in CUSTOMERS:
    print(c["name"])

CUSTOMERS[0]["email"] = "alice.new@example.com"
```

---

## Part 7 — Collections

```python
from collections import defaultdict, namedtuple, Counter
import copy
from nexusmart import CUSTOMERS, ORDERS, PRODUCTS

# 1
by_cust = defaultdict(list)
for o in ORDERS:
    by_cust[o["customer_id"]].append(o)

# 2
alice_products = {o["product_id"] for o in ORDERS if o["customer_id"] == 1}

# 3
all_ids = {c["id"] for c in CUSTOMERS}
with_orders = {o["customer_id"] for o in ORDERS}
no_orders = all_ids - with_orders  # {4, 5}

# 4
original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)
deep[0].append(99)
assert original == [[1, 2], [3, 4]]

# 6
OrderLine = namedtuple("OrderLine", ["order_id", "customer_id", "qty", "unit_price", "status"])
lines = [OrderLine(o["order_id"], o["customer_id"], o["qty"], o["unit_price"], o["status"]) for o in ORDERS]
total = sum(ln.qty * ln.unit_price for ln in lines if ln.status == "completed")
```

---

## Part 8 — Control Flow

```python
def is_valid_email(s):
    return bool(s) and isinstance(s, str) and "@" in s and "." in s.split("@")[-1]

def classify_severity(event: dict) -> str:
    match event:
        case {"severity": "error", "code": int(c)}:
            return f"ERROR:{c}"
        case {"severity": "warning", "code": int(c)}:
            return f"WARN:{c}"
        case _:
            return "UNKNOWN"

threshold = config.get("min") if config.get("min") is not None else 100
```

---

## Part 9 — Loops

```python
from itertools import islice
from nexusmart import ORDERS, CUSTOMERS

for o in ORDERS:
    if o["customer_id"] == 1:
        print(o["order_id"])

for i, o in enumerate(ORDERS, start=1):
    print(i, o["order_id"])

def batched(it, n):
    it = iter(it)
    while batch := list(islice(it, n)):
        yield batch

# Fix mutate-while-iterate
items = [1, 2, 3, 4, 5]
items = [x for x in items if x % 2 != 0]
```

---

## Part 10 — Functions

```python
import time
import functools

def normalize_email(record):
    e = record.get("email")
    return e.strip().lower() if e else None

def append_to(item, target=None):
    if target is None:
        target = []
    target.append(item)
    return target

def log_duration(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        out = func(*args, **kwargs)
        print(f"{func.__name__}: {time.perf_counter() - t0:.3f}s")
        return out
    return wrapper

# Late binding fix
fns = [lambda i=i: i for i in range(3)]

def merge_configs(default, **overrides):
    out = default.copy()
    out.update(overrides)
    return out
```

---

## Part 11 — Comprehensions

```python
from nexusmart import CUSTOMERS, PRODUCTS, ORDERS

us_emails = [c["email"] for c in CUSTOMERS if c["country"] == "US"]
product_names = {p["id"]: p["name"] for p in PRODUCTS}
categories = {p["category"] for p in PRODUCTS}
high_price_count = sum(1 for o in ORDERS if o["unit_price"] > 100)
```

---

## Part 12 — Iterators & Generators

```python
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.strip()

class Countdown:
    def __init__(self, n):
        self.n = n
    def __iter__(self):
        return self
    def __next__(self):
        if self.n <= 0:
            raise StopIteration
        self.n -= 1
        return self.n + 1

def completed_totals(orders):
    for o in orders:
        if o["status"] == "completed":
            yield o["qty"] * o["unit_price"]

# list(gen); list(gen) — second is empty because generator exhausted
```

---

## Part 13 — Exceptions

```python
class PipelineError(Exception):
    pass
class ExtractError(PipelineError):
    pass
class TransformError(PipelineError):
    pass

def clean_with_errors(rows):
    good, bad = [], []
    for i, row in enumerate(rows, 1):
        try:
            good.append(clean_csv_record(row))
        except ValueError as e:
            bad.append({"line": i, "error": str(e), "row": row})
    return good, bad
```

---

## Part 14 — Files

```python
import csv, json
from nexusmart import ORDERS

with open("orders.json", "w", encoding="utf-8") as f:
    json.dump(ORDERS, f, indent=2, ensure_ascii=False)

completed = [o for o in ORDERS if o["status"] == "completed"]
with open("completed.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=completed[0].keys())
    w.writeheader()
    w.writerows(completed)

# NDJSON stream read
def read_ndjson(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)
```

---

## Part 15–16 — Modules & OOP (sketches)

```python
# dataclass OrderLine — see Part 16
from dataclasses import dataclass

@dataclass
class OrderLine:
    order_id: int
    qty: int
    unit_price: float
    @property
    def total(self):
        return self.qty * self.unit_price
```

---

## Part 17 — Functional

```python
from functools import reduce
from nexusmart import ORDERS

expensive = list(filter(lambda o: o["unit_price"] > 100, ORDERS))
max_line = reduce(
    lambda a, b: max(a, b),
    (o["qty"] * o["unit_price"] for o in ORDERS),
    0.0,
)
```

---

## Part 18 — Performance

- `sys.getsizeof(list(range(10**6)))` ≫ `sys.getsizeof(range(10**6))`  
- `in list` → O(n); `in set` → O(1) average  
- Nested `ORDERS × CUSTOMERS` → O(n × m)  

---

## Part 19 — Advanced

```python
from pathlib import Path
from datetime import datetime, timezone
from nexusmart import ORDERS

list(Path(".").glob("*.csv"))
datetime.fromisoformat("2026-01-15T08:30:00+00:00")

def revenue(orders: list[dict]) -> float:
    return sum(o["qty"] * o["unit_price"] for o in orders if o["status"] == "completed")
```

---

## Part 20 — Capstone Project 1

See full script in repository history or build from Part 20 §20.1 pattern:

- `customers_by_id` dict lookup  
- Filter `status == "completed"`  
- Write `reports/revenue_by_customer.csv` + `reports/summary.json`  
- `logging.info` per stage  

**Expected total revenue (completed):** `$1,809.96`

---

## Part 21 — Before Pandas

```python
from nexusmart import ORDERS
lines = [
    {"order_id": o["order_id"], "line_total": o["qty"] * o["unit_price"]}
    for o in ORDERS
    if o["status"] == "completed"
]
mask = [o["status"] == "completed" for o in ORDERS]
filtered = [o for o, m in zip(ORDERS, mask) if m]
```

---

## Part 22–23 — Conceptual Answers

**Airflow:** Parse-time vs run-time; pass `python_callable=fn` not `fn()`; idempotent `output/dt={ds}/`.

**Spark transformations:** `map`, `filter`, `select`, `join`, `groupBy`  
**Actions:** `count`, `collect`, `show`, `write`, `take`

**`conn` before `rdd.map`:** connection not picklable — open inside `mapPartitions`.

---

## Part 24 — Bugs

1. `backup = original` → shared reference; use `.copy()` or `deepcopy`.  
2. `[lambda: i for i in range(3)]` → all return 2; use `lambda i=i: i`.  
3. Second `list(gen)` empty — generators one-shot.  
4. `user_id is 1000` → use `==`; `is` only for `None` and sentinels.

---

*End of solutions index. Extend as you add custom exercises.*
