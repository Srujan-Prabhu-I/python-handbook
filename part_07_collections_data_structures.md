# Part 7: Collections and Data Structures

> **After Parts 4–6** you understand scalar types and strings. Here you master **lists, tuples, sets, and dicts** — the structures behind every REST API payload, service-layer object, cache entry, and database row mapping.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Variables as references; mutability vs rebinding | 3 |
| Built-in types; truthiness | 4 |
| `in` complexity preview; `+=` on lists vs ints | 5 |
| String immutability; basic slicing | 6 |
| NexusMart dataset introduced (`CUSTOMERS`, `ORDERS`) | 0 |

**Not in this chapter:** iterator protocol details (**12**), custom classes (**16**), `collections.abc` ABCs (**19**).

---

## Learning Objectives

1. Choose the right collection for lookup, ordering, and deduplication  
2. Explain list/dict/set **internals** and **Big-O** for common operations  
3. Avoid **aliasing**, **shallow copy**, and **`append()` returns None** bugs  
4. Use **`defaultdict`**, **`Counter`**, and **`deque`** in data engineering services (grouping, metrics, queues)  
5. Join NexusMart `CUSTOMERS` and `ORDERS` using dict lookups  
6. **Build, inspect, and traverse** nested structures (`list` of `dict`) — the shape behind every NexusMart example  

---

## Overview

Python's built-in collections are the workhorses of every Python program. Understanding their **internal implementation** is what separates a competent developer from an excellent one.

| Collection | Ordered | Mutable | Duplicates | Internal Structure |
|---|---|---|---|---|
| `list` | ✅ Yes | ✅ Yes | ✅ Yes | Dynamic array |
| `tuple` | ✅ Yes | ❌ No | ✅ Yes | Fixed array |
| `set` | ❌ No | ✅ Yes | ❌ No | Hash table |
| `frozenset` | ❌ No | ❌ No | ❌ No | Hash table |
| `dict` | ✅ Yes (3.7+) | ✅ Yes | Keys: ❌ | Hash table |

> **NexusMart data shape:** Examples in this chapter import `CUSTOMERS`, `ORDERS`, and `PRODUCTS` from `nexusmart.py` — each is a **`list` of `dict`** (rows and columns). The **full explanation** (how that structure is created, accessed, joined, and copied) is in **§7.4.1** after dictionary basics. If `from nexusmart import ORDERS` confuses you before you reach §7.4.1, jump there first, then return to §7.2 namedtuple and the rest.

---

## 7.1 Lists

### Formal Definition

A **list** is a mutable, ordered sequence that can hold objects of any type. Internally, it is implemented as a **dynamic array of pointers** to Python objects.

### Internal Structure: Dynamic Array

```text
    PyListObject
   +---------------+
   | ob_refcnt     |            Dynamic Array of Pointers (Allocated: 8)
   | ob_type       |            +----+----+----+----+----+----+----+----+
   | ob_size: 5    |            | [0]| [1]| [2]| [3]| [4]| [5]| [6]| [7]|
   | allocated: 8  |            +--+-+--+-+--+-+--+-+--+-+----+----+----+
   | ob_item ----------.           |    |    |    |    |  \___   ___/
   +---------------+   |           |    |    |    |    |      \ /
                       |           v    v    v    v    v    Empty (Reserved)
                       '--------> [10] [20] [30] [40] [50]
                                  Int Objects on Heap
```

A Python list is **not** a linked list. It's a contiguous array of **pointers** (references) to objects stored elsewhere in memory.

```c
// CPython's list structure (simplified)
typedef struct {
    PyObject_VAR_HEAD
    PyObject **ob_item;    // Pointer to array of pointers
    Py_ssize_t allocated;  // Allocated capacity (≥ length)
} PyListObject;
```

| Field | Description |
|---|---|
| `ob_size` | Current number of elements (length) |
| `ob_item` | Pointer to the array of element pointers |
| `allocated` | Total allocated slots (capacity ≥ length) |

### Over-Allocation Strategy

When a list needs to grow, CPython **over-allocates** to avoid resizing on every `append()`:

```python
import sys

sizes = []
lst = []
for i in range(25):
    lst.append(i)
    sizes.append(sys.getsizeof(lst))

# Capacity grows in chunks: 0 → 4 → 8 → 16 → 24 → 32 → ...
# NOT one-by-one — this makes append() amortized O(1)
```

### Complexity Analysis

| Operation | Average | Worst | Notes |
|---|---|---|---|
| `lst[i]` (index) | O(1) | O(1) | Direct array access |
| `lst.append(x)` | **O(1)*** | O(n) | *Amortized — occasional resize is O(n) |
| `lst.insert(0, x)` | O(n) | O(n) | Must shift all elements right |
| `lst.pop()` | O(1) | O(1) | Remove from end |
| `lst.pop(0)` | O(n) | O(n) | Must shift all elements left |
| `x in lst` | O(n) | O(n) | Linear scan |
| `lst.remove(x)` | O(n) | O(n) | Scan + shift |
| `lst.sort()` | O(n log n) | O(n log n) | Timsort |
| `len(lst)` | O(1) | O(1) | Stored as attribute |
| `lst[i:j]` (slice) | O(j-i) | O(n) | Creates new list |
| `lst.extend(other)` | O(k) | O(k) | k = len(other) |

### ⚠️ Mental Model: append() Returns None

> **❌ Wrong Mental Model**: "`my_list.append(x)` returns the new list."
>
> **✅ Correct Mental Model**: "`append()`, `sort()`, `reverse()`, and other in-place mutating methods return `None`. They modify the list and return nothing."
>
> **Why Beginners Get Confused**: In other languages, chaining like `list.add(x).add(y)` is common. In Python, mutation methods return `None` to signal that the operation was in-place.

```python
# ❌ Common bug
result = [1, 2, 3].append(4)
print(result)    # None (NOT [1, 2, 3, 4]!)

# ✅ Correct usage
lst = [1, 2, 3]
lst.append(4)    # Modifies lst in-place, returns None
print(lst)       # [1, 2, 3, 4]

# Same for sort()
sorted_list = [3, 1, 2].sort()
print(sorted_list)    # None!

# Use sorted() to get a NEW sorted list
sorted_list = sorted([3, 1, 2])  # Returns new list: [1, 2, 3]
```

### List Operations

```python
# Creation
lst = [1, 2, 3]
lst = list(range(10))
lst = [0] * 10              # [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
lst = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]

# Adding elements
lst.append(4)               # Add to end: O(1) amortized
lst.insert(0, -1)           # Add at index: O(n)
lst.extend([5, 6])          # Add multiple: O(k)
lst += [7, 8]               # Same as extend (in-place for lists)

# Removing elements
lst.pop()                   # Remove and return last: O(1)
lst.pop(0)                  # Remove and return first: O(n)
lst.remove(3)               # Remove first occurrence of value 3: O(n)
del lst[2]                  # Remove by index: O(n)
lst.clear()                 # Remove all: O(n)

# Searching
lst = [10, 20, 30, 20, 40]
lst.index(20)               # 1 (first occurrence)
lst.count(20)               # 2
20 in lst                   # True: O(n)

# Sorting
lst.sort()                  # In-place sort: O(n log n)
lst.sort(reverse=True)      # Descending
lst.sort(key=str.lower)     # Custom key function
sorted_lst = sorted(lst)    # Returns NEW sorted list

# Copying
shallow = lst.copy()        # Shallow copy
shallow = lst[:]            # Shallow copy (slice)
shallow = list(lst)         # Shallow copy (constructor)

import copy
deep = copy.deepcopy(lst)   # Deep copy (for nested lists)
```

### ⚠️ Shallow vs Deep Copy

> **❌ Wrong Mental Model**: "`.copy()` gives me a completely independent copy."
>
> **✅ Correct Mental Model**: "`.copy()` creates a new list but the **elements inside still point to the same objects**. For nested structures (list of lists), the inner lists are shared."

```python
# Shallow copy trap with nested lists
original = [[1, 2], [3, 4]]
shallow = original.copy()

shallow[0].append(99)       # Mutates the SHARED inner list
print(original)             # [[1, 2, 99], [3, 4]] — Surprise!
print(shallow)              # [[1, 2, 99], [3, 4]]

# Deep copy — fully independent
import copy
original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)

deep[0].append(99)
print(original)             # [[1, 2], [3, 4]] — Unaffected
print(deep)                 # [[1, 2, 99], [3, 4]]
```

### List Slicing and Copy Semantics (Quick Reference)

| Expression | Copies outer list? | Copies inner objects? |
|------------|-------------------|---------------------|
| `lst[:]` | Yes (shallow) | No — shared |
| `lst.copy()` | Yes (shallow) | No — shared |
| `list(lst)` | Yes (shallow) | No — shared |
| `copy.deepcopy(lst)` | Yes (deep) | Yes — independent |

See **Part 24** for shallow-copy bugs in nested API request/response objects.

---

## 7.2 Tuples

### Formal Definition

A **tuple** is an immutable, ordered sequence. Internally, it is a **fixed-size array** of pointers to objects — similar to a list but without the dynamic resizing machinery.

### Internal Structure

```c
// CPython's tuple structure (simplified)
typedef struct {
    PyObject_VAR_HEAD
    PyObject *ob_item[1];    // Fixed-size array of pointers (allocated at creation)
} PyTupleObject;
```

| Property | List | Tuple |
|---|---|---|
| Mutable | ✅ Yes | ❌ No |
| Dynamic resizing | ✅ Yes (over-allocates) | ❌ No (exact size) |
| Memory overhead | Higher (allocated > size) | Lower (exact fit) |
| Hashable | ❌ No | ✅ Yes (if all elements are hashable) |

### Memory Comparison

```python
import sys

lst = [1, 2, 3, 4, 5]
tpl = (1, 2, 3, 4, 5)

print(sys.getsizeof(lst))   # 104 bytes (includes over-allocation)
print(sys.getsizeof(tpl))   # 80 bytes (exact fit)
```

### ⚠️ Tuple Immutability — What It Really Means

> **❌ Wrong Mental Model**: "A tuple's contents can never change."
>
> **✅ Correct Mental Model**: "A tuple's **references** are fixed — you can't add, remove, or replace elements. But if a tuple contains a **mutable** object (like a list), that object CAN be modified."

```python
# Tuple containing a mutable list
t = (1, 2, [3, 4])
# t[0] = 10            # TypeError! Can't replace element
# t[2] = [5, 6]        # TypeError! Can't replace element

t[2].append(5)          # WORKS! The list itself is mutable
print(t)                # (1, 2, [3, 4, 5])

# The tuple's references are fixed, but the referenced object can change
```

### When to Use Tuples

| Use Case | Why Tuple |
|---|---|
| **Dictionary keys** | Tuples are hashable (if elements are) |
| **Function return values** | `return x, y` returns a tuple |
| **Named data records** | `("Alice", 30, "NYC")` — fixed structure |
| **Constants** | Communicate immutability intent |
| **Unpacking** | `x, y, z = my_tuple` |
| **Performance** | Slightly faster creation and iteration than lists |

### Named Tuples (`collections.namedtuple`)

#### Formal Definition

A **named tuple** is a factory-built **subclass of `tuple`** whose elements also have **field names** (attributes). You get tuple semantics — fixed length, ordered, indexable — plus readable access like `record.customer_id` instead of `record[2]`.

```python
from collections import namedtuple

# namedtuple(typename, field_names) → a NEW CLASS
OrderLine = namedtuple("OrderLine", ["order_id", "customer_id", "qty", "unit_price"])
```

| Property | Detail |
|----------|--------|
| **Base type** | `tuple` — `isinstance(x, tuple)` is `True` |
| **Mutability** | Immutable — cannot assign `line.qty = 5` |
| **Fields** | Fixed at class creation time |
| **Memory** | Similar to plain tuple (slightly more than tuple for field metadata) |
| **Hashable** | Yes, if every field value is hashable |

#### Mental Models

> 💡 **Initial intuition:**  
> "A named tuple is a mini-class without writing a class body."

> ⚠ **Wrong mental model:**  
> "A named tuple is a dictionary with attribute access."

> ✅ **Correct mental model:**  
> "It is still a **tuple** under the hood. Names are labels for positions `0..n-1`. `_asdict()` is a **view/conversion** for serialization — not the internal storage."

#### Why Not a Plain Tuple or Dict?

| Approach | Pros | Cons |
|----------|------|------|
| `("Alice", 1, 29.99)` | Lightweight | Positional — easy to mix up field order |
| `{"name": "Alice", "qty": 1}` | Flexible keys | Mutable; more memory; not hashable as a whole |
| **`namedtuple`** | Readable, immutable, tuple unpacking | Fixed schema; no validation logic |
| `@dataclass` (**Part 16**) | Methods, defaults, typing | Heavier; use when you need behavior |

#### Creating and Using Named Tuples

```python
from collections import namedtuple

OrderLine = namedtuple("OrderLine", ["order_id", "customer_id", "qty", "unit_price"])

line = OrderLine(1, 1, 2, 29.99)

# Attribute access (readable)
print(line.customer_id)     # 1

# Index access (still a tuple)
print(line[2])              # 2

# Unpacking (still a tuple)
oid, cid, qty, price = line

# Length, iteration, membership
print(len(line))            # 4
for field in line:
    print(field)

# Convert to dict for JSON/logging
print(line._asdict())
# {'order_id': 1, 'customer_id': 1, 'qty': 2, 'unit_price': 29.99}

# "Update" — returns NEW instance (original unchanged)
line2 = line._replace(qty=3)
print(line.qty, line2.qty)  # 2  3
```

#### Immutability Trap (Same as Tuple)

```python
Line = namedtuple("Line", ["items"])
row = Line(items=[1, 2])
row.items.append(3)   # Allowed — mutating the list INSIDE the tuple
# row.items = []      # AttributeError — cannot rebind the field
```

#### Worked Example: NexusMart Order Lines

> **Prerequisite:** Read **§7.4.1 NexusMart: Nested Collections** below (after dict basics) if `from nexusmart import ORDERS` feels like magic. That section explains how `ORDERS` is a **list of dicts** and how each field maps into `OrderLine`.

```python
from collections import namedtuple
from nexusmart import ORDERS

OrderLine = namedtuple("OrderLine", ["order_id", "customer_id", "qty", "unit_price", "status"])

lines = [
    OrderLine(o["order_id"], o["customer_id"], o["qty"], o["unit_price"], o["status"])
    for o in ORDERS
]

completed_total = sum(
    ln.qty * ln.unit_price
    for ln in lines
    if ln.status == "completed"
)
print(f"${completed_total:,.2f}")   # $1,809.96
```

#### Modern Alternative: `typing.NamedTuple`

```python
from typing import NamedTuple

class OrderLine(NamedTuple):
    order_id: int
    customer_id: int
    qty: int
    unit_price: float
    status: str

# Same usage as namedtuple factory; supports type checkers (mypy)
```

Use **`collections.namedtuple`** when you want a quick factory; use **`class OrderLine(NamedTuple)`** when you want field types documented (**Part 19**).

#### Common Mistakes

| Mistake | Fix |
|---------|-----|
| `namedtuple("OrderLine", "a b c")` typo in field string | Use list: `["a", "b", "c"]` |
| Expecting `line["qty"]` | Use `line.qty` or `line[2]` |
| Mutating fields | Use `_replace()` to build a new instance |
| Using namedtuple when you need methods/validation | Use `@dataclass` (**Part 16**) |

---

### `collections.deque` — Double-Ended Queue

#### Formal Definition

A **`deque`** (pronounced "deck") is a **mutable, ordered** sequence optimized for **O(1) append and pop at both ends**. It is implemented as a **doubly-linked list of blocks** in CPython — not a dynamic array like `list`.

| Operation | `list` | `deque` |
|-----------|--------|---------|
| `append` / `pop` at end | O(1)* | O(1) |
| `insert` / `pop` at front | O(n) | O(1) |
| Random access `d[i]` | O(1) | O(n) |
| Use as FIFO queue | ❌ avoid `pop(0)` | ✅ `popleft()` |

```python
from collections import deque

q = deque(maxlen=3)   # optional bounded ring buffer
q.append(1)
q.append(2)
q.appendleft(0)         # 0, 1, 2
q.popleft()             # 0 — O(1)
```

**Data engineering:** work queues, sliding windows, BFS-style processing, buffering stream batches.

---

## 7.3 Sets

### Formal Definition

A **set** is a mutable, unordered collection of **unique, hashable** elements. Internally, it is implemented as a **hash table** (similar to a dict but without values).

### Internal Structure: Hash Table

The set uses hashing to achieve O(1) average-case lookups:

1. **Hash the element**: `hash(element)` produces an integer
2. **Compute index**: `hash(element) % table_size` gives the slot
3. **Handle collisions**: Open addressing (probe to next slot)

### Complexity Analysis

| Operation | Average | Worst | Notes |
|---|---|---|---|
| `x in s` | **O(1)** | O(n) | Hash table lookup |
| `s.add(x)` | **O(1)** | O(n) | Hash + insert |
| `s.remove(x)` | **O(1)** | O(n) | Hash + remove |
| `s.discard(x)` | **O(1)** | O(n) | Like remove, no error if missing |
| `s1 \| s2` (union) | O(len(s1)+len(s2)) | — | Creates new set |
| `s1 & s2` (intersection) | O(min(len(s1),len(s2))) | — | Checks smaller set |
| `s1 - s2` (difference) | O(len(s1)) | — | Check each of s1 in s2 |

### `frozenset` — Immutable Set

#### Formal Definition

A **`frozenset`** is an **immutable** unordered collection of unique hashable elements. It supports read-only set operations (union, intersection, etc.) and is **hashable** — so it can be an element of another set or a dict key.

```python
active = frozenset({"completed", "pending"})
# active.add("cancelled")   # AttributeError — immutable

# Use as dict key or set element
rules = {frozenset({"US", "UK"}): "region_a"}
```

| Use `set` | Use `frozenset` |
|-----------|-----------------|
| Build/change membership over time | Fixed category vocabulary |
| Local deduplication | Keys grouping immutable categories |

---

### Hashability Requirement

```python
# Hashable types can be set elements
s = {1, 2.0, "hello", (1, 2), True, None, frozenset({3, 4})}

# Unhashable types CANNOT be set elements
# s = {[1, 2]}         # TypeError! Lists are not hashable
# s = {{1: 2}}         # TypeError! Dicts are not hashable
# s = {{1, 2}}         # TypeError! Sets are not hashable
```

### Set Operations (Mathematical)

```python
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

# Union (all elements from both)
a | b                    # {1, 2, 3, 4, 5, 6, 7, 8}
a.union(b)               # Same

# Intersection (common elements)
a & b                    # {4, 5}
a.intersection(b)        # Same

# Difference (in a but not in b)
a - b                    # {1, 2, 3}
a.difference(b)          # Same

# Symmetric Difference (in one but not both)
a ^ b                    # {1, 2, 3, 6, 7, 8}
a.symmetric_difference(b) # Same

# Subset / Superset
{1, 2} <= {1, 2, 3}     # True (subset)
{1, 2, 3} >= {1, 2}     # True (superset)
{1, 2} < {1, 2, 3}      # True (proper subset)
```

### Data Engineering Connections: Deduplication & Idempotency

```python
# Duplicate request IDs in a retry storm (client resent same POST twice)
raw_ids = [101, 102, 101, 103, 102, 104, 101]
unique_ids = list(set(raw_ids))    # order not preserved — fine for membership checks

# Preserve order while deduplicating (audit log replay)
def deduplicate_ordered(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

unique_ordered = deduplicate_ordered(raw_ids)  # [101, 102, 103, 104]

# dict.fromkeys preserves insertion order (Python 3.7+)
unique_ordered = list(dict.fromkeys(raw_ids))
```

**Production use:** idempotency keys, deduplicating webhook deliveries, tracking processed message IDs in a worker.

### Data Engineering Connections: Fast Lookups

```python
# Skip orders already persisted (load existing IDs once per batch job)
existing_ids = set(fetch_existing_order_ids_from_db())
new_orders = [o for o in incoming_orders if o["order_id"] not in existing_ids]

# Permission sets: roles granted vs roles required for an endpoint
user_roles = set(current_user["roles"])
required_roles = {"admin", "billing"}
has_access = bool(user_roles & required_roles)  # intersection non-empty?

# Compare two microservice caches / feature-flag cohorts
cohort_a = set(load_beta_users())
cohort_b = set(load_premium_users())
in_both = cohort_a & cohort_b
only_beta = cohort_a - cohort_b
```

**Why sets here:** O(1) membership after one-time load — critical when checking thousands of requests against a role or id allowlist.

---

## 7.4 Dictionaries

### Formal Definition

A **dict** is a mutable mapping of **unique, hashable keys** to arbitrary values. Since Python 3.7, dictionaries **maintain insertion order** (guaranteed by language specification).

### Internal Structure: Hash Table

```text
  Key          hash(key) % size      Entries Array (Open Addressing)
+--------+                         +---+-------+-----------+-------------+
| "name" |---------- (1) --------->| 0 |       |  <empty>  |   <empty>   |
+--------+                         | 1 |  h1   |  "name"   |   "Alice"   |
                                   | 2 |       |  <empty>  |   <empty>   |
+--------+                         | 3 |  h2   |   "age"   |     30      |
| "age"  |---------- (3) --------->| 4 |       |  <empty>  |   <empty>   |
+--------+                         | 5 |  h3   |  "city"   |    "NYC"    |
                                   | 6 |       |  <empty>  |   <empty>   |
+--------+                         | 7 |       |  <empty>  |   <empty>   |
| "city" |---------- (5) --------->+---+-------+-----------+-------------+
+--------+
```

Since Python 3.6, CPython uses a **compact dict** implementation with two arrays:

1. **Hash table (indices array)**: Maps hash → index into the entries array
2. **Entries array**: Stores `[hash, key, value]` tuples in insertion order

```python
d = {"name": "Alice", "age": 30, "city": "NYC"}

# Lookup process:
# 1. hash("name") → some integer
# 2. integer % table_size → index in hash table
# 3. hash table[index] → position in entries array
# 4. entries[position] → ("name", "Alice")
```

### Complexity Analysis

| Operation | Average | Worst | Notes |
|---|---|---|---|
| `d[key]` (lookup) | **O(1)** | O(n) | Hash table lookup |
| `d[key] = value` (insert) | **O(1)** | O(n) | Hash + insert |
| `del d[key]` (delete) | **O(1)** | O(n) | Hash + delete |
| `key in d` | **O(1)** | O(n) | Hash table lookup |
| `len(d)` | O(1) | O(1) | Stored attribute |
| Iteration | O(n) | O(n) | Over entries array (ordered) |

### Dict Operations

```python
# Creation
d = {"name": "Alice", "age": 30}
d = dict(name="Alice", age=30)
d = dict([("name", "Alice"), ("age", 30)])
d = dict.fromkeys(["a", "b", "c"], 0)    # {"a": 0, "b": 0, "c": 0}
d = {x: x**2 for x in range(5)}          # {0:0, 1:1, 2:4, 3:9, 4:16}

# Access
d["name"]                    # "Alice" (raises KeyError if missing)
d.get("name")                # "Alice" (returns None if missing)
d.get("salary", 0)           # 0 (custom default)

# Modification
d["name"] = "Bob"            # Update existing
d["salary"] = 75000          # Add new
d.update({"age": 31, "city": "NYC"})  # Merge
d |= {"age": 31, "city": "NYC"}       # Merge (Python 3.9+)
new_d = d | {"extra": True}           # Merge into new dict (Python 3.9+)

# Removal
del d["city"]                # Remove key (KeyError if missing)
value = d.pop("salary")     # Remove and return (KeyError if missing)
value = d.pop("salary", 0)  # Remove and return (default if missing)
last = d.popitem()           # Remove and return last inserted item
d.clear()                    # Remove all

# Views
d.keys()                     # dict_keys(['name', 'age'])
d.values()                   # dict_values(['Alice', 30])
d.items()                    # dict_items([('name', 'Alice'), ('age', 30)])

# setdefault — get value or set it if missing
d.setdefault("country", "US")  # Returns "US", sets it if "country" was missing
```

### ⚠️ Dict Mental Model: KeyError vs get()

```python
config = {"host": "localhost", "port": 5432}

# ❌ Crashes on missing key
db_name = config["database"]    # KeyError!

# ✅ Safe access with get()
db_name = config.get("database", "default_db")

# ✅ Check first
if "database" in config:
    db_name = config["database"]
```

### Merging Dictionaries

```python
# Method 1: update() — modifies in-place
d1 = {"a": 1, "b": 2}
d1.update({"b": 3, "c": 4})    # d1 = {"a": 1, "b": 3, "c": 4}

# Method 2: | operator (Python 3.9+) — creates new dict
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
merged = d1 | d2                 # {"a": 1, "b": 3, "c": 4}

# Method 3: ** unpacking
merged = {**d1, **d2}            # {"a": 1, "b": 3, "c": 4}
```

### 7.4.1 NexusMart: Nested Collections (Read Before `defaultdict` Examples)

Every hands-on example in this chapter — `defaultdict`, `Counter`, joins, and the capstone at the end — uses the same dataset from [Part 0](part_00_before_python.md). It lives in `nexusmart.py` in your lab folder.

**If you skip this section, Part 7 will feel like it jumps straight to `namedtuple` and imports without showing how the data was built.** This section closes that gap.

#### What “nested” means here

NexusMart does **not** use a special Python type. It uses two built-ins you just studied:

| Piece | Python type | Role |
|-------|-------------|------|
| Whole table (`ORDERS`, `CUSTOMERS`, …) | `list` | Ordered collection of **rows** |
| One row | `dict` | One record: **column name → value** |

So **“list of dictionaries”** means: outer `list`, inner `dict`. Same shape as a JSON array of objects or rows from a CSV loaded into memory.

```
ORDERS  →  [  {row0}, {row1}, {row2}, ...  ]
                ↑       ↑
              dict    dict     keys = field names ("order_id", "qty", ...)
```

#### The three tables (canonical data)

Open `nexusmart.py` or run from the handbook directory:

```bash
python3 -c "from nexusmart import CUSTOMERS, PRODUCTS, ORDERS; print(len(CUSTOMERS), len(PRODUCTS), len(ORDERS))"
```

| Variable | Rows | Each row is a dict with keys (columns) |
|----------|------|----------------------------------------|
| `CUSTOMERS` | 5 | `id`, `name`, `email`, `country` |
| `PRODUCTS` | 4 | `id`, `name`, `category`, `price` |
| `ORDERS` | 5 | `order_id`, `customer_id`, `product_id`, `qty`, `unit_price`, `status` |

One order row (a single `dict`):

```python
{
    "order_id": 1,
    "customer_id": 1,
    "product_id": 101,
    "qty": 1,
    "unit_price": 1299.99,
    "status": "completed",
}
```

Canonical facts (exercises assume these — do not contradict them):

| Fact | Detail |
|------|--------|
| Customers with **no orders** | David (`id` 4), Eve (`id` 5) |
| Alice (`id` 1) | Orders 1, 2, 5 |
| Carol (`id` 3) | Order 4 only (`pending`) |
| Cancelled | `order_id` 5 |
| Line amount | `qty * unit_price` on each order row |

#### Mental models

> 💡 **Initial intuition:**  
> "`ORDERS` is like a spreadsheet: the **list** is all rows; each **dict** is one row; **keys** are column headers."

> ⚠ **Wrong mental model:**  
> "`from nexusmart import ORDERS` runs a database or builds rows at import time."

> ✅ **Correct mental model:**  
> "Import only **binds names** to objects that already exist. `ORDERS` was created when `nexusmart.py` was loaded — using **list and dict literals** (or `append`) written in that file."

#### How the nested structure is **created** (four ways)

**1. List of dict literals** (what `nexusmart.py` uses)

```python
ORDERS = [
    {"order_id": 1, "customer_id": 1, "product_id": 101, "qty": 1, "unit_price": 1299.99, "status": "completed"},
    {"order_id": 2, "customer_id": 1, "product_id": 102, "qty": 2, "unit_price": 29.99, "status": "completed"},
]
```

**2. Start empty, append one row at a time**

```python
ORDERS = []
ORDERS.append({
    "order_id": 3,
    "customer_id": 2,
    "product_id": 103,
    "qty": 1,
    "unit_price": 449.99,
    "status": "completed",
})
```

**3. Build rows in a loop** (same shape as reading a file line-by-line in **Part 14**)

```python
raw_rows = [
    (4, 3, 101, 1, 1299.99, "pending"),
    (5, 1, 104, 1, 49.99, "cancelled"),
]
ORDERS = []
for order_id, customer_id, product_id, qty, unit_price, status in raw_rows:
    ORDERS.append({
        "order_id": order_id,
        "customer_id": customer_id,
        "product_id": product_id,
        "qty": qty,
        "unit_price": unit_price,
        "status": status,
    })
```

**4. List comprehension** (compact; **Part 11** goes deeper)

```python
keys = ["order_id", "customer_id", "qty", "unit_price", "status"]
ORDERS = [
    dict(zip(keys, (1, 1, 1, 1299.99, "completed"))),
    dict(zip(keys, (2, 1, 2, 29.99, "completed"))),
]
```

In real data pipelines, rows often come from `request.json()` (list of dicts), ORM `.all()` serialized to JSON, or CSV uploads parsed into dicts — same **list-of-dict** shape.

#### How to **inspect** and **access** rows

Run in the REPL (from the folder containing `nexusmart.py`):

```python
from nexusmart import ORDERS, CUSTOMERS

# Types — confirm list → dict
print(type(ORDERS))           # <class 'list'>
print(type(ORDERS[0]))        # <class 'dict'>
print(ORDERS[0].keys())

# Index = row number (0-based)
first = ORDERS[0]
print(first["order_id"], first["status"])

# Loop = every row is one dict
for order in ORDERS:
    print(order["order_id"], order["qty"] * order["unit_price"])

# Safe access when key might be missing
print(order.get("discount", 0.0))
```

| Expression | Meaning |
|------------|---------|
| `ORDERS` | The whole table (list) |
| `ORDERS[i]` | Row `i` (one dict) |
| `ORDERS[i]["qty"]` | Column `qty` in row `i` |
| `for o in ORDERS:` | `o` is each row dict |
| `o["status"]` | Value in column `status` |

#### Lookup table: list of dicts → dict for O(1) joins

Scanning `CUSTOMERS` for every order is O(customers × orders). Build an **id → row** map once:

```python
from nexusmart import CUSTOMERS, ORDERS

customers_by_id = {c["id"]: c for c in CUSTOMERS}
# {1: {"id": 1, "name": "Alice Chen", ...}, 2: {...}, ...}

order = ORDERS[0]
customer = customers_by_id[order["customer_id"]]
print(customer["name"], order["qty"] * order["unit_price"])
```

This pattern is the pure-Python version of a SQL `JOIN` on `customer_id = id`. The capstone at the end of this chapter uses the same idea.

#### Shallow copy with list of dicts

A **list of dicts** is a nested structure: copying the list does **not** copy the dicts inside.

```python
import copy
from nexusmart import ORDERS

shallow = ORDERS.copy()       # new list, same dict objects inside
deep = copy.deepcopy(ORDERS)  # new list AND new dict per row

shallow[0]["qty"] = 999
print(ORDERS[0]["qty"])       # 999 — original row dict was shared!

deep[0]["qty"] = 1           # only affects deep copy if you deep-copied first
```

Use `copy.deepcopy` when you must mutate rows in a scratch copy without touching the canonical dataset.

#### From dict row → `namedtuple` (bridge to §7.2)

Later examples convert each order **dict** into an **`OrderLine` namedtuple** for readable fields (`.qty` instead of `["qty"]`):

```python
from collections import namedtuple
from nexusmart import ORDERS

OrderLine = namedtuple(
    "OrderLine",
    ["order_id", "customer_id", "qty", "unit_price", "status"],
)

# Positional: field order MUST match namedtuple field list
line = OrderLine(
    ORDERS[0]["order_id"],
    ORDERS[0]["customer_id"],
    ORDERS[0]["qty"],
    ORDERS[0]["unit_price"],
    ORDERS[0]["status"],
)

# All rows — list comprehension over the list of dicts
lines = [
    OrderLine(o["order_id"], o["customer_id"], o["qty"], o["unit_price"], o["status"])
    for o in ORDERS
]

# Equivalent: unpack dict keys as keyword arguments (field names must match)
line = OrderLine(**{k: ORDERS[0][k] for k in OrderLine._fields})
```

| Storage | Best for |
|---------|----------|
| `list` of `dict` | JSON/API/CSV shape, flexible keys, request payloads, ORM rows |
| `namedtuple` | Fixed schema, attribute access, immutable service-layer records |
| `@dataclass` (**Part 16**) | Validation, methods, defaults |

You do **not** replace `ORDERS` in `nexusmart.py` with namedtuples in exercises unless asked — you **transform** at read time.

#### Mini-drill (do this once in the REPL)

```python
from collections import Counter, defaultdict
from nexusmart import CUSTOMERS, ORDERS

# 1) How many orders?
assert len(ORDERS) == 5

# 2) First row keys
assert "order_id" in ORDERS[0]

# 3) Group by status (defaultdict preview)
by_status = defaultdict(list)
for o in ORDERS:
    by_status[o["status"]].append(o)
assert len(by_status["completed"]) == 3

# 4) Count statuses (Counter preview)
assert Counter(o["status"] for o in ORDERS)["pending"] == 1

# 5) Customer ids with at least one order
order_customer_ids = {o["customer_id"] for o in ORDERS}
all_customer_ids = {c["id"] for c in CUSTOMERS}
no_orders = all_customer_ids - order_customer_ids
assert no_orders == {4, 5}
```

If all assertions pass, you understand the shape every NexusMart example in this chapter assumes.

---

### `defaultdict` — Dict With Automatic Defaults

#### Formal Definition

A **`defaultdict`** is a subclass of `dict` that calls a **factory function** to supply a default value when you access a **missing key** — instead of raising `KeyError`.

```python
from collections import defaultdict

counts = defaultdict(int)      # factory: int → 0
groups = defaultdict(list)     # factory: list → []
```

#### Mental Models

> ⚠ **Wrong:** "`defaultdict` creates all keys upfront."  
> ✅ **Correct:** "Keys are created **lazily** on first access — `counts['new_key']` inserts `new_key` with default value."

```python
# Counting — no KeyError on first sighting
word_counts = defaultdict(int)
for word in words:
    word_counts[word] += 1

# Grouping records by key
from nexusmart import ORDERS
by_status = defaultdict(list)
for order in ORDERS:
    by_status[order["status"]].append(order)

# Custom factory (use lambda for parameterized defaults)
by_customer = defaultdict(lambda: {"total": 0.0, "count": 0})
```

| Pattern | Factory | Typical use |
|---------|---------|-------------|
| Counting | `int` | `d[k] += 1` |
| Grouping | `list` | `d[k].append(item)` |
| Nested structure | `lambda: defaultdict(...)` | Multi-level grouping |

**Caution:** `defaultdict` will create a key even if you only **read** to check existence. Use normal `dict` + `.get()` when you must not insert keys accidentally.

---

### `Counter` — Multiset / Frequency Map

#### Formal Definition

A **`Counter`** is a `dict` subclass specialized for **counting hashable objects**. Keys are elements; values are integer counts (missing key ⇒ count `0`).

```python
from collections import Counter

counts = Counter(["apple", "banana", "apple"])
print(counts["apple"])          # 2
print(counts["mango"])          # 0 — no KeyError
print(counts.most_common(1))    # [('apple', 2)]
```

#### Mental Models

> 💡 **Initial intuition:** "A histogram in one object."

> ✅ **Correct:** "Counters support **arithmetic** (`+`, `-`, `&`, `|`) as multiset math — useful for comparing file fingerprints or category distributions between runs."

```python
# NexusMart: orders per status
from nexusmart import ORDERS

status_counts = Counter(o["status"] for o in ORDERS)
print(status_counts)            # Counter({'completed': 3, 'pending': 1, 'cancelled': 1})

# Compare two snapshots (conceptual)
run_a = Counter(...)
run_b = Counter(...)
only_in_b = run_b - run_a
```

| Method | Purpose |
|--------|---------|
| `most_common(n)` | Top n `(element, count)` pairs |
| `elements()` | Iterator repeating each key by count |
| `total()` | Sum of all counts (3.10+) |
| `+`, `-` | Add/subtract counts |

**Data Engineering use:** HTTP status histograms, error-code counters, rate-limit bucket counts, endpoint hit metrics.

### Data Engineering Connections: Dictionary Patterns

```python
# O(1) lookup table — avoid scanning a list per request
users_by_id = {user["id"]: user for user in users_list}
user = users_by_id.get(target_id)    # O(1) lookup

# Request body validation (required JSON fields)
required_fields = {"name", "email", "age"}
record_fields = set(record.keys())
missing = required_fields - record_fields
if missing:
    raise ValueError(f"Missing fields: {missing}")

# Normalizing API input before persistence
def normalize_user_payload(raw):
    return {
        "full_name": f"{raw['first_name']} {raw['last_name']}",
        "email": raw["email"].lower(),
        "age_group": "adult" if raw["age"] >= 18 else "minor",
    }

# Aggregating metrics in memory before flush to Redis/DB
from collections import defaultdict
revenue_by_region = defaultdict(float)
for sale in sales_data:
    revenue_by_region[sale["region"]] += sale["amount"]
```

---

## Performance Comparison

| Operation | List | Tuple | Set | Dict |
|---|---|---|---|---|
| Create | `[1,2,3]` | `(1,2,3)` | `{1,2,3}` | `{"a":1}` |
| Index/Key lookup | O(1) | O(1) | N/A | O(1) |
| Search (`in`) | **O(n)** | **O(n)** | **O(1)** | **O(1)** |
| Append/Add | O(1)* | N/A | O(1)* | O(1)* |
| Insert at beginning | **O(n)** | N/A | N/A | N/A |
| Delete | O(n) | N/A | O(1)* | O(1)* |
| Sort | O(n log n) | N/A | N/A | N/A |
| Memory | Medium | **Low** | High | High |

*Amortized

### When to Use What

| Need | Use | Why |
|---|---|---|
| Ordered, mutable sequence | `list` | Dynamic array, fast append |
| Fixed, immutable record | `tuple` | Lightweight, hashable |
| Fast membership testing | `set` | O(1) hash table lookup |
| Key-value mapping | `dict` | O(1) hash table lookup |
| Deduplication | `set` | Unique by definition |
| Counting | `Counter` | Purpose-built for counting |
| Grouping | `defaultdict(list)` | Auto-creates missing keys |
| Queue (FIFO) | `deque` | O(1) operations at both ends |

---

## Summary

| Collection | Key Insight |
|---|---|
| **List** | Dynamic array of pointers; O(1) append, O(n) insert at front |
| **Tuple** | Fixed array; lighter than list, hashable, use for fixed data |
| **Set** | Hash table; O(1) membership testing, no duplicates |
| **Dict** | Hash table; O(1) key lookup, insertion-ordered since 3.7 |

## Worked Example: Revenue by Customer (NexusMart)

Use data from [Part 0](part_00_before_python.md) (`CUSTOMERS`, `ORDERS`).

### Goal

Total **completed** order line revenue per customer name.

### Code

```python
from nexusmart import CUSTOMERS, ORDERS

customers_by_id = {c["id"]: c for c in CUSTOMERS}
revenue_by_name = {}

for order in ORDERS:
    if order["status"] != "completed":
        continue
    cid = order["customer_id"]
    name = customers_by_id[cid]["name"]
    line_total = order["qty"] * order["unit_price"]
    revenue_by_name[name] = revenue_by_name.get(name, 0.0) + line_total

for name, total in sorted(revenue_by_name.items(), key=lambda x: -x[1]):
    print(f"{name}: ${total:,.2f}")
```

### Execution Trace (first two completed orders)

```
Order 1: Alice, 1 * 1299.99 → revenue_by_name["Alice Chen"] = 1299.99
Order 2: Alice, 2 * 29.99   → revenue_by_name["Alice Chen"] = 1359.97
Order 3: Bob,   1 * 449.99  → revenue_by_name["Bob Singh"] = 449.99
(Skip order 4 — pending; skip order 5 — cancelled)
```

### Output

```
Alice Chen: $1,359.97
Bob Singh: $449.99
```

### Step-by-Step Explanation

1. **Dict comprehension** builds O(1) lookup `customers_by_id`.  
2. **`get(name, 0.0)`** avoids KeyError when first seeing a customer.  
3. **Filter in loop** — only `completed` rows count (control flow preview from **Part 8**).  
4. David and Eve never appear — they have no orders in `ORDERS`.  

---

## Practice Problems

1. Build `orders_by_customer_id` as `defaultdict(list)` grouping all NexusMart orders.  
2. Return a **set** of `product_id` values ordered by Alice.  
3. Find **customers with no orders** using set difference on ids.  
4. Deep-copy a list of lists; mutate inner list; prove original unchanged.  
5. Explain why `[].append(1)` returns `None` and fix code that assigns its result.  
6. Create `OrderLine` namedtuple from each NexusMart order; sum completed line totals via `.qty` and `.unit_price`.  

---

## Interview Questions

**Beginner:** List vs tuple — when use each? — Mutable ordered vs immutable fixed; tuple hashable if elements hashable.  

**Intermediate:** Why is `x in my_list` slow but `x in my_set` fast? — O(n) scan vs O(1) hash lookup.  

**Advanced:** Shallow vs deep copy with nested dicts in a list? — `.copy()` shares inner dicts; `copy.deepcopy` for full independence.  

---

## Data Engineering Connections

Collections are the vocabulary of data engineering systems:

- **`dict`**: JSON request/response bodies, config objects, in-memory caches keyed by id, ORM row maps.
- **`set`**: role/permission checks, idempotency tracking, duplicate detection, feature-flag cohorts.
- **`list`**: ordered query results, batch inserts, middleware stacks, event queues (prefer `deque` for FIFO).
- **`defaultdict`**: grouping events by `user_id` before bulk write; auto-vivifying nested structures in serializers.
- **`Counter`**: metrics and profiling (status codes, error types) without a full observability stack yet.
- **`namedtuple` / dataclass`**: stable service-layer records between handler and repository.

Choosing the wrong structure (list scan vs dict lookup) is one of the easiest ways to turn an API from milliseconds into seconds under load.

---

## Data Engineering Interview Perspective

### Beginner

**Q:** When would you use a `set` instead of a `list` in a data engineering service?

**Expected answer:** When you need fast membership testing (`x in s`) or deduplication. Lists are O(n) for `in`; sets are O(1) average.

**Follow-up:** Does order matter? If yes, how do you dedupe while preserving order?

### Intermediate

**Q:** You shallow-copy a list of dicts representing cached API responses and mutate one inner dict. What breaks?

**Expected answer:** Shallow copy shares inner dict objects. Mutation affects the original cache — other requests see stale/wrong data. Need `deepcopy` or immutable records.

**Production trade-off:** deepcopy is safer but slower; prefer immutable dataclasses or copy-on-write patterns in hot paths.

### Advanced

**Q:** Why are dict keys required to be hashable? Give a data engineering example where using a list as a key fails.

**Expected answer:** Dicts use hash tables; keys must be hashable and immutable enough for stable hashes. Example: using `[tenant_id, user_id]` as key fails — use `tuple` or a composite string key `f"{tenant_id}:{user_id}"`.

---

## Production Notes

- Use **`set`** for membership filters on large id lists loaded once per worker startup.
- Use **`deque`** for FIFO work queues — never `list.pop(0)` in request hot paths.
- **`dict.get`** / **`setdefault`** for sparse aggregations in streaming handlers (flush periodically).
- **Shallow copy of nested dicts** in module-level caches causes cross-request data leaks — code review red flag.
- Document **canonical sort order** when serializing dicts to JSON for stable API responses and ETags.
- **`frozenset`** for immutable permission sets shared across threads without accidental mutation.

---

## Future Relevance

| Tool | Collections connection |
|------|------------------------|
| **FastAPI** | Request body → `dict`; Pydantic models wrap validated dicts into typed objects |
| **Django** | QuerySet → list of model instances; `values()` → list of dicts |
| **PostgreSQL** | Rows map naturally to dicts; composite keys often become tuple keys or string slugs |
| **Redis** | `HGETALL` → dict; `SADD`/`SISMEMBER` → set semantics for sessions and rate limits |
| **Dockerized apps** | Config from env vars often merged into nested dicts — understand aliasing when overriding |

---

## Professional Notes

- Use **`set`** for membership filters on large id lists loaded once.  
- Use **`deque`** for FIFO queues — never `list.pop(0)` in hot paths.  
- **`dict.get`** / **`setdefault`** for sparse aggregations in streaming handlers.  
- Document **canonical sort order** when converting dicts to API responses.  

---

## What's Next

**Part 8: Control Flow** — truthiness, guard clauses, and `match-case` for routing API events and validation branches.

---

## Revision Checklist

- [ ] Can you explain list's internal dynamic array structure?
- [ ] Can you explain why `append()` is O(1) amortized but `insert(0, x)` is O(n)?
- [ ] Can you explain why `append()` returns `None`?
- [ ] Can you explain the difference between shallow and deep copy?
- [ ] Can you explain tuple immutability with a mutable element inside?
- [ ] Can you explain what makes an object hashable?
- [ ] Can you explain how hash tables achieve O(1) lookups?
- [ ] Can you explain what a named tuple is and how it differs from dict and `@dataclass`?
- [ ] Can you use `_replace()` and `_asdict()` on named tuples?
- [ ] Can you explain when to use `frozenset` vs `set`?
- [ ] Can you use `defaultdict`, `Counter`, and `deque` appropriately?
- [ ] Can you use set operations (union, intersection, difference) for data analysis?
- [ ] Can you design efficient lookup tables using dictionaries?
- [ ] Can you explain NexusMart as a **list of dicts** and create a two-row `ORDERS` table yourself?
- [ ] Can you access `ORDERS[i]["qty"]` and loop `for o in ORDERS` without confusion?
- [ ] Can you build `customers_by_id = {c["id"]: c for c in CUSTOMERS}` and use it in a join?
- [ ] Can you explain why `ORDERS.copy()` does not isolate row dicts from mutation?

---

*Previous: [Part 6 — Strings Deep Dive](part_06_strings_deep_dive.md) | Next: [Part 8 — Control Flow](part_08_control_flow.md)*
