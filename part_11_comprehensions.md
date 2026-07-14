# Part 11: Comprehensions

> **After Part 10** you write functions and loops. Here you express **transforms and filters** in one line — the idiomatic Python style Pandas vectorization will mirror later.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| `for` loops; `if` / filtering | 8–9 |
| Lists, sets, dicts | 7 |
| Functions returning values | 10 |

**Not in this chapter:** custom generator functions with `yield` (**12**).

---

## Learning Objectives

1. Write **list, set, and dict** comprehensions with optional `if` filters  
2. Choose **list vs generator** expression for memory  
3. Build **lookup dicts** and rename maps for ETL  
4. Know when a comprehension is **too complex** for one line  
5. Compute NexusMart metrics with comprehensions and gen expressions  

---

## 11.1 List Comprehensions

### Formal Definition

A **list comprehension** is a concise way to create lists by applying an expression to each element of an iterable, optionally filtering elements. It's syntactic sugar over a `for` loop with `append()`.

### Syntax

```python
# Basic: [expression for item in iterable]
squares = [x**2 for x in range(10)]

# With filter: [expression for item in iterable if condition]
even_squares = [x**2 for x in range(10) if x % 2 == 0]

# With transformation + filter
clean_names = [name.strip().title() for name in raw_names if name.strip()]

# Nested loops
pairs = [(x, y) for x in range(3) for y in range(3)]
# Equivalent to:
# for x in range(3):
#     for y in range(3):
#         pairs.append((x, y))
```

### Comparison: Comprehension vs Loop

```python
# Traditional loop
result = []
for record in records:
    if record['status'] == 'active':
        result.append(record['name'].upper())

# List comprehension — same logic, more readable
result = [r['name'].upper() for r in records if r['status'] == 'active']
```

### Performance

```python
import timeit

# List comprehension is ~30% faster than equivalent loop
# Because it's optimized at the bytecode level

# Loop
def with_loop():
    result = []
    for i in range(10000):
        result.append(i ** 2)
    return result

# Comprehension
def with_comp():
    return [i ** 2 for i in range(10000)]

# Comprehension wins — fewer bytecode instructions, no attribute lookup for append
```

### When NOT to Use Comprehensions

```python
# ❌ Too complex — use a loop instead
result = [
    transform(x, y, z) 
    for x in data 
    if validate(x) 
    for y in x.children 
    if y.active 
    for z in y.items 
    if z.value > threshold
]

# ✅ Better as a loop with clear steps
result = []
for x in data:
    if not validate(x):
        continue
    for y in x.children:
        if not y.active:
            continue
        for z in y.items:
            if z.value > threshold:
                result.append(transform(x, y, z))
```

**Rule of thumb**: If a comprehension doesn't fit on one or two readable lines, use a loop.

---

## 11.2 Set Comprehensions

```python
# Create a set of unique values
unique_cities = {record['city'] for record in records}

# With filtering
large_cities = {r['city'] for r in records if r['population'] > 1_000_000}

# Deduplication with transformation
normalized_emails = {email.strip().lower() for email in raw_emails}
```

---

## 11.3 Dictionary Comprehensions

```python
# Basic dict comprehension
squares = {x: x**2 for x in range(6)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Swap keys and values
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
# {1: 'a', 2: 'b', 3: 'c'}

# Build lookup table
users_by_id = {u['id']: u for u in users_list}

# Filter a dictionary
config = {"host": "db", "port": 5432, "debug": True, "verbose": True}
non_bool_config = {k: v for k, v in config.items() if not isinstance(v, bool)}
```

### Data Engineering: Schema Mapping

```python
# Column rename mapping
column_map = {"old_name": "new_name", "cust_id": "customer_id", "amt": "amount"}

def rename_columns(record, mapping):
    return {mapping.get(k, k): v for k, v in record.items()}

# Type coercion mapping
type_map = {"id": int, "name": str, "amount": float, "active": bool}

def coerce_types(record, type_map):
    return {k: type_map[k](v) if k in type_map else v for k, v in record.items()}
```

---

## 11.4 Generator Expressions

### Formal Definition

A **generator expression** looks like a list comprehension but uses parentheses `()` instead of brackets `[]`. It creates a **lazy iterator** that generates values one at a time, using O(1) memory.

### ⚠️ Critical Difference: List Comprehension vs Generator Expression

> **❌ Wrong Mental Model**: "Generator expressions are just a different syntax for list comprehensions."
>
> **✅ Correct Mental Model**: "List comprehensions create the **entire list in memory**. Generator expressions create a **lazy iterator** that produces values one at a time. For large datasets, this difference is the difference between running and crashing."

```python
import sys

# List comprehension — creates ALL values in memory
lst = [x**2 for x in range(1_000_000)]
print(sys.getsizeof(lst))        # ~8,000,056 bytes (8 MB)

# Generator expression — creates values on demand
gen = (x**2 for x in range(1_000_000))
print(sys.getsizeof(gen))        # 200 bytes (constant!)

# Both can be iterated the same way
total_list = sum([x**2 for x in range(1_000_000)])   # Creates list first
total_gen = sum(x**2 for x in range(1_000_000))      # Never creates list
# Same result, but gen version uses O(1) memory
```

### When to Use Generator Expressions

| Use Generator Expression | Use List Comprehension |
|---|---|
| Processing large datasets | Need to access elements multiple times |
| Only need to iterate once | Need random access (`result[i]`) |
| As argument to `sum()`, `max()`, `min()`, `any()`, `all()` | Need `len()`, slicing, or indexing |
| Memory is a concern | Result list is small |

```python
# Perfect for aggregation (single pass)
total = sum(sale['amount'] for sale in sales if sale['status'] == 'completed')
avg = sum(r['score'] for r in records) / len(records)
has_error = any(r['status'] == 'error' for r in records)
all_valid = all(r.get('email') for r in records)

# Finding first match
first_error = next((r for r in records if r['status'] == 'error'), None)
```

### Data Engineering: Memory-Efficient Processing

```python
# Process millions of records without loading all into memory
def read_records(filepath):
    """Generator that yields one record at a time."""
    with open(filepath) as f:
        for line in f:
            yield json.loads(line)

# Chain generators for lazy pipeline
records = read_records('data.jsonl')
active = (r for r in records if r['active'])
transformed = (transform(r) for r in active)
# NOTHING has been processed yet — all lazy!

# Processing happens here, one record at a time
for record in transformed:
    insert_to_db(record)
```

---

## Worked Example: NexusMart Completed Line Totals

```python
from nexusmart import ORDERS

# List comprehension — materialize all totals
totals = [
    o["qty"] * o["unit_price"]
    for o in ORDERS
    if o["status"] == "completed"
]
revenue = sum(totals)

# Generator expression — same logic, no intermediate list
revenue = sum(
    o["qty"] * o["unit_price"]
    for o in ORDERS
    if o["status"] == "completed"
)

# Dict comprehension — lookup by order_id
orders_by_id = {o["order_id"]: o for o in ORDERS}

# Set comprehension — unique statuses
statuses = {o["status"] for o in ORDERS}
```

### Execution Trace (`revenue` generator form)

```
Iterator over ORDERS:
  order 1 completed → yield 1299.99 → running sum
  order 2 completed → yield 59.98
  order 3 completed → yield 449.99
  order 4 pending   → skipped by if
  order 5 cancelled → skipped
sum() consumes generator → 1809.96
```

---

## Summary

| Type | Syntax | Creates | Memory |
|---|---|---|---|
| List Comprehension | `[expr for x in iter]` | `list` | O(n) — all in memory |
| Set Comprehension | `{expr for x in iter}` | `set` | O(n) — all in memory |
| Dict Comprehension | `{k: v for x in iter}` | `dict` | O(n) — all in memory |
| Generator Expression | `(expr for x in iter)` | lazy iterator | O(1) — one at a time |

---

## Practice Problems

1. List comp: emails of US customers from `CUSTOMERS`.  
2. Dict comp: `product_id → name` from `PRODUCTS`.  
3. Set comp: unique `category` values in `PRODUCTS`.  
4. Generator: count orders where `unit_price > 100` without building a list.  
5. Refactor a 3-nested comprehension into nested loops (readability exercise).  

---

## Interview Questions

**Beginner:** List comp vs `for` + `append`? — Same semantics; comp often faster and more readable.  

**Intermediate:** When use `(x for x in iter)` vs `[x for x in iter]`? — Generator for single-pass / large data; list for reuse and indexing.  

**Advanced:** Can dict comp keys collide? — Yes; later keys overwrite earlier.  

---

## Professional Notes

- Prefer **gen expressions** inside `sum()`, `any()`, `max()` for large files.  
- **Dict comprehensions** are the standard pattern for id → record lookups.  
- If a comprehension needs **comments**, use a loop instead.  

---

## What's Next

**Part 12: Iterables, Iterators, and Generators** — the protocol behind comprehensions and streaming ETL.

---

## Revision Checklist

- [ ] Can you write list, set, dict comprehensions with filtering?
- [ ] Can you explain when to use a generator expression vs list comprehension?
- [ ] Can you explain the memory difference between `[x for x in range(10**7)]` and `(x for x in range(10**7))`?
- [ ] Can you use generator expressions with `sum()`, `any()`, `all()`?
- [ ] Can you refactor a complex comprehension into a readable loop?
- [ ] Can you build data engineering lookup tables with dict comprehensions?
- [ ] Can you chain generator expressions for lazy data pipelines?

---

*Previous: [Part 10 — Functions](part_10_functions.md) | Next: [Part 12 — Iterables, Iterators, and Generators](part_12_iterables_iterators_generators.md)*
