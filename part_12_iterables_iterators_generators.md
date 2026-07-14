# Part 12: Iterables, Iterators, and Generators

> **This is one of the most important chapters in the handbook.** After Parts 9 and 11, you used `for` and comprehensions without seeing the machinery. Here you learn the **iteration protocol** — the foundation of streaming HTTP responses, log tailing, bulk imports, and memory-efficient background jobs.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| `for` loop desugaring (conceptual) | 9 |
| Generator expressions | 11 |
| Functions; `yield` keyword mentioned | 10 |

**Not in this chapter:** `async for` / async generators.

---

## Learning Objectives

1. Distinguish **iterable** vs **iterator** vs **generator**  
2. Use `iter()` / `next()` manually and explain `StopIteration`  
3. Write **generator functions** and chain lazy service stages  
4. Explain **iterator exhaustion** and why generators are one-shot  
5. Stream NexusMart orders from a generator without loading all rows into RAM  

---

## 12.1 The Iterable Protocol

### Formal Definition

An **iterable** is any object that can return an iterator. Technically, it's any object that implements the `__iter__()` method (which returns an iterator), OR the `__getitem__()` method with integer indices starting from 0.

![Iterator Protocol](diagrams/iterator_protocol.png)

### What Objects Are Iterable?

| Object | Iterable? | How |
|---|---|---|
| `list`, `tuple` | ✅ | Has `__iter__()` |
| `str` | ✅ | Has `__iter__()` |
| `dict` | ✅ | Iterates over keys |
| `set`, `frozenset` | ✅ | Has `__iter__()` |
| `range` | ✅ | Has `__iter__()` |
| `file` | ✅ | Has `__iter__()` (yields lines) |
| `int`, `float` | ❌ | Not iterable |
| `None` | ❌ | Not iterable |
| Generator objects | ✅ | Is itself an iterator |

### Testing if Something is Iterable

```python
# Method 1: Try iterating (EAFP — Pythonic)
try:
    iter(obj)
    print("Iterable")
except TypeError:
    print("Not iterable")

# Method 2: Check for protocol (LBYL)
from collections.abc import Iterable
print(isinstance([1,2,3], Iterable))   # True
print(isinstance(42, Iterable))         # False
```

---

## 12.2 The Iterator Protocol

### Formal Definition

An **iterator** is an object that implements two methods:
1. `__iter__()` — returns the iterator itself (so iterators are also iterable)
2. `__next__()` — returns the next value, or raises `StopIteration` when exhausted

### ⚠️ The Most Misunderstood Distinction in Python

> **❌ Wrong Mental Model**: "Iterable and iterator are the same thing."
>
> **✅ Correct Mental Model**: "An iterable is something you CAN iterate over. An iterator is the object that DOES the iterating — it maintains state (current position) and produces values one at a time."
>
> **Why Beginners Get Confused**: You can use both in a `for` loop, so they seem identical. But they behave very differently: an iterable can be iterated over **multiple times** (creates fresh iterator each time), while an iterator can only be consumed **once**.

```python
# ITERABLE — can iterate multiple times
my_list = [1, 2, 3]

# First iteration
for x in my_list:
    print(x)          # 1, 2, 3

# Second iteration — works fine!
for x in my_list:
    print(x)          # 1, 2, 3

# ITERATOR — can iterate only ONCE
my_iter = iter([1, 2, 3])

# First iteration
for x in my_iter:
    print(x)          # 1, 2, 3

# Second iteration — NOTHING! Iterator is exhausted.
for x in my_iter:
    print(x)          # (no output)
```

### Manual Iterator Usage

```python
my_list = [10, 20, 30]

# Get an iterator from the iterable
it = iter(my_list)       # Calls my_list.__iter__()

# Get values one at a time
print(next(it))          # 10  — Calls it.__next__()
print(next(it))          # 20
print(next(it))          # 30
# print(next(it))        # StopIteration exception!

# Safe: provide default
print(next(it, "DONE"))  # "DONE" (no exception)
```

### Building a Custom Iterator

```python
class CountDown:
    """Iterator that counts down from n to 1."""
    
    def __init__(self, start):
        self.current = start
    
    def __iter__(self):
        return self              # Iterator returns itself
    
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value

# Usage
for num in CountDown(5):
    print(num)               # 5, 4, 3, 2, 1
```

### What `for` Really Does

```python
# This for loop:
for item in [10, 20, 30]:
    print(item)

# Is equivalent to:
_iter = iter([10, 20, 30])     # Step 1: Get iterator
while True:
    try:
        item = next(_iter)      # Step 2: Get next value
    except StopIteration:
        break                   # Step 3: Stop on exhaustion
    print(item)                 # Step 4: Execute body
```

---

## 12.3 `iter()` and `next()`

### Two-Argument `iter()` — The Sentinel Form

```python
# iter(callable, sentinel) — calls callable until sentinel is returned
import random

# Roll a die until we get a 6
rolls = list(iter(lambda: random.randint(1, 6), 6))
print(rolls)   # e.g., [3, 2, 5, 1, 4] — stops BEFORE the 6

# Read lines from a file until empty line
with open('data.txt') as f:
    for line in iter(f.readline, ''):
        process(line)
```

---

## 12.4 Generators — The `yield` Keyword

### Formal Definition

A **generator function** is a function that contains the `yield` keyword. When called, it returns a **generator object** (which is an iterator) instead of executing the function body immediately.

![Generator Lifecycle](diagrams/generator_lifecycle.png)

### How Generators Work

```python
def countdown(n):
    """Generator that yields n, n-1, ..., 1"""
    print("Generator started")
    while n > 0:
        print(f"About to yield {n}")
        yield n                     # Suspend here, produce value
        print(f"Resumed after yielding {n}")
        n -= 1
    print("Generator exhausted")

# Creating the generator does NOT execute the function body
gen = countdown(3)
print(type(gen))    # <class 'generator'>

# Each next() call executes until the next yield
print(next(gen))    # "Generator started" → "About to yield 3" → returns 3
print(next(gen))    # "Resumed after yielding 3" → "About to yield 2" → returns 2
print(next(gen))    # "Resumed after yielding 2" → "About to yield 1" → returns 1
# next(gen)         # "Resumed after yielding 1" → "Generator exhausted" → StopIteration
```

### ⚠️ Generator Mental Model

> **❌ Wrong Mental Model**: "A generator is a function that returns a list of values."
>
> **✅ Correct Mental Model**: "A generator is a **resumable function** that suspends at each `yield` point, saving its entire local state (variables, instruction pointer). It produces values one at a time, **lazily** — nothing is computed until `next()` is called."

### Generator vs Function

| Aspect | Regular Function | Generator Function |
|---|---|---|
| Keyword | `return` | `yield` |
| Execution | Runs to completion | Suspends at each yield |
| Return type | Single value | Generator object (iterator) |
| Memory | Holds all results | O(1) — one value at a time |
| Reusable | Yes (call again) | No (exhausted after one pass) |
| State | Lost after return | Preserved between yields |

### ⚠️ Iterator Exhaustion — Critical Understanding

> **❌ Wrong Mental Model**: "I can loop over a generator multiple times."
>
> **✅ Correct Mental Model**: "A generator can only be iterated ONCE. After exhaustion, it produces no more values. To iterate again, you must create a new generator."

```python
def squares(n):
    for i in range(n):
        yield i ** 2

# Create generator
gen = squares(5)

# First pass — works
print(list(gen))     # [0, 1, 4, 9, 16]

# Second pass — EMPTY! Generator is exhausted
print(list(gen))     # [] ← Nothing!

# Must create a new generator
gen = squares(5)     # Fresh generator
print(list(gen))     # [0, 1, 4, 9, 16]
```

---

## 12.5 Lazy Evaluation

### Formal Definition

**Lazy evaluation** means values are computed only when needed — "on demand." This is the opposite of **eager evaluation**, where all values are computed immediately.

### Lazy vs Eager Comparison

```python
import sys

# EAGER — computes and stores ALL values immediately
eager = [x ** 2 for x in range(1_000_000)]
print(sys.getsizeof(eager))    # ~8 MB

# LAZY — computes values ONE AT A TIME when requested
lazy = (x ** 2 for x in range(1_000_000))
print(sys.getsizeof(lazy))     # ~200 bytes

# Both give the same results when consumed
print(sum(eager))
print(sum(lazy))               # Same total, fraction of the memory
```

### Chaining Lazy Operations

```python
# Build a pipeline of lazy transformations — NOTHING executes yet
def read_lines(path):
    with open(path) as f:
        for line in f:
            yield line.strip()

def parse_json(lines):
    for line in lines:
        yield json.loads(line)

def filter_active(records):
    for record in records:
        if record.get('active'):
            yield record

def transform(records):
    for record in records:
        yield {
            'id': record['id'],
            'name': record['name'].upper(),
            'score': record['score'] * 100,
        }

# Build pipeline — NO DATA FLOWS YET
lines = read_lines('data.jsonl')
records = parse_json(lines)
active = filter_active(records)
transformed = transform(active)

# NOW data flows — one record at a time through the entire chain
for record in transformed:
    insert_to_db(record)
# Peak memory: ONE record + overhead, regardless of file size
```

---

## 12.6 Streaming Data Processing

### Processing Files Larger Than RAM

```python
def process_large_csv(filepath, batch_size=10000):
    """Process a multi-GB CSV file with constant memory."""
    import csv
    
    def read_csv_records(path):
        with open(path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for record in reader:
                yield record
    
    def clean_record(record):
        return {
            'id': int(record['id']),
            'name': record['name'].strip().title(),
            'amount': float(record['amount']),
        }
    
    def batch_records(records, size):
        batch = []
        for record in records:
            batch.append(record)
            if len(batch) >= size:
                yield batch
                batch = []
        if batch:
            yield batch
    
    # Pipeline: read → clean → batch → insert
    raw = read_csv_records(filepath)
    cleaned = (clean_record(r) for r in raw)
    batches = batch_records(cleaned, batch_size)
    
    total = 0
    for batch in batches:
        insert_batch_to_db(batch)
        total += len(batch)
        print(f"Inserted {total} records...")
    
    return total
```

### `yield from` — Delegating to Sub-Generators

```python
# Without yield from
def flatten(nested):
    for sublist in nested:
        for item in sublist:
            yield item

# With yield from (Python 3.3+) — cleaner
def flatten(nested):
    for sublist in nested:
        yield from sublist     # Delegates to sublist's iterator

list(flatten([[1, 2], [3, 4], [5]]))  # [1, 2, 3, 4, 5]

# Recursive flattening with yield from
def deep_flatten(data):
    for item in data:
        if isinstance(item, (list, tuple)):
            yield from deep_flatten(item)  # Recurse with yield from
        else:
            yield item

list(deep_flatten([1, [2, [3, 4], 5], [6, 7]]))  # [1, 2, 3, 4, 5, 6, 7]
```

### Generator `.send()` — Two-Way Communication

```python
def accumulator():
    """Generator that accumulates values sent to it."""
    total = 0
    while True:
        value = yield total    # Yield current total, receive new value
        if value is None:
            break
        total += value

gen = accumulator()
next(gen)            # Initialize (advance to first yield) → 0
gen.send(10)         # Send 10, get total → 10
gen.send(20)         # Send 20, get total → 30
gen.send(5)          # Send 5, get total → 35
```

---

## 12.7 Building an Iterable Class

```python
class DataStream:
    """Iterable that can be iterated multiple times (creates fresh iterator each time)."""
    
    def __init__(self, filepath):
        self.filepath = filepath
    
    def __iter__(self):
        """Return a fresh iterator each time."""
        with open(self.filepath) as f:
            for line in f:
                yield json.loads(line.strip())

# Can iterate multiple times!
stream = DataStream('data.jsonl')

# First pass — count records
count = sum(1 for _ in stream)

# Second pass — process records (creates NEW iterator via __iter__)
for record in stream:
    process(record)
```

---

## Common Mistakes

### Mistake 1: Trying to Iterate an Exhausted Generator

```python
gen = (x for x in range(5))
list_1 = list(gen)     # [0, 1, 2, 3, 4]
list_2 = list(gen)     # [] — EMPTY! Already exhausted

# Fix: Recreate the generator, or use a list if you need multiple passes
```

### Mistake 2: Confusing `return` and `yield`

```python
# This is a REGULAR function — returns a list
def get_items():
    return [1, 2, 3]

# This is a GENERATOR — yields items one at a time
def get_items():
    yield 1
    yield 2
    yield 3
```

### Mistake 3: Using a Generator Where a List is Needed

```python
gen = (x for x in range(10))
print(len(gen))     # TypeError: object of type 'generator' has no len()
print(gen[5])       # TypeError: 'generator' object is not subscriptable

# Generators don't support len(), indexing, or slicing
# Convert to list first if you need these operations
```

---

## Interview Questions

| Question | Key Answer |
|---|---|
| What is the difference between an iterable and an iterator? | Iterable has `__iter__()` that returns an iterator. Iterator has `__next__()` and maintains state. |
| Can you iterate over a generator twice? | No. Generators are exhausted after one pass. Create a new one. |
| What is lazy evaluation? | Values computed on demand, not in advance. O(1) memory for processing large datasets. |
| What does `yield` do? | Suspends the function, produces a value, saves state. Resumes on next `next()` call. |
| Why use generators over lists? | Memory efficiency. Process GB of data with constant memory. |
| What is `yield from`? | Delegates iteration to a sub-generator or iterable. |
| How does `for` loop work internally? | Calls `iter()` to get iterator, then `next()` repeatedly until `StopIteration`. |

---

## Summary

| Concept | Key Takeaway |
|---|---|
| **Iterable** | Has `__iter__()` → can be used in `for` loop; re-iterable |
| **Iterator** | Has `__next__()` → produces values one at a time; single-use |
| **Generator** | Function with `yield` → lazy iterator; O(1) memory |
| **Lazy evaluation** | Compute on demand → essential for large data processing |
| **yield from** | Delegate to sub-generator → cleaner recursive generators |
| **Exhaustion** | Generators/iterators are one-shot; lists are re-iterable |

## Worked Example: Lazy NexusMart Pipeline

```python
from nexusmart import ORDERS

def iter_completed(orders):
    for o in orders:
        if o["status"] == "completed":
            yield o

def line_totals(orders):
    for o in orders:
        yield o["order_id"], o["qty"] * o["unit_price"]

# Chain: no list of all orders in memory beyond ORDERS itself
for order_id, total in line_totals(iter_completed(ORDERS)):
    print(order_id, total)
```

Output: `(1, 1299.99)`, `(2, 59.98)`, `(3, 449.99)` — one line at a time.

---

## Practice Problems

1. Manually iterate a list with `it = iter([1,2,3])` and three `next()` calls.  
2. Write `read_lines(path)` generator yielding stripped lines.  
3. Explain why `list(gen); list(gen)` second call is empty.  
4. Implement a class `Countdown(n)` that is an iterator.  
5. Chain three generator stages: filter → transform → aggregate sum.  

---

## Data Engineering Connections

Generators are how data pipelines stay fast under load:

- **Streaming responses**: yield JSON lines or CSV chunks instead of building a 500MB list in memory.
- **Log processors**: tail files and webhook batches one event at a time.
- **Bulk imports**: read upload rows lazily in a Celery worker.
- **Pagination**: generator over DB cursor pages instead of `SELECT *` into RAM.

---

## Data Engineering Interview Perspective

**Beginner:** Iterable vs iterator?  
**Intermediate:** Why can't you iterate the same generator twice?  
**Advanced:** When would you expose a generator from an API endpoint vs materialize a list?  
**Answer trade-off:** generators save memory; lists allow random access and length — choose based on client needs and worker memory.

---

## Production Notes

- Materializing a million-row generator in a request handler causes OOM — stream or paginate.
- `yield from` simplifies delegating to sub-generators in nested JSON tree walks.
- Iterator exhaustion: calling `next()` twice on a consumed generator always raises `StopIteration`.

---

## Future Relevance

| Tool | Generators in practice |
|------|------------------------|
| **FastAPI** | `StreamingResponse` over a generator |
| **Django** | `StreamingHttpResponse` for large exports |
| **Celery** | Chunked processing in long tasks |
| **PostgreSQL** | Server-side cursors yield rows lazily |

---

## Professional Notes

- Prefer generators for large file reads and export endpoints.  
- `yield from` simplifies delegating to sub-generators in recursive tree walks.  
- Never materialize unbounded iterators in request handlers without pagination.  

---

## What's Next

**Part 13: Exception Handling** — fail safely in production APIs and workers.

---

## Revision Checklist

- [ ] Can you explain the difference between iterable and iterator?
- [ ] Can you manually use `iter()` and `next()` to iterate?
- [ ] Can you implement a custom iterator class with `__iter__` and `__next__`?
- [ ] Can you write a generator function and explain `yield` mechanics?
- [ ] Can you explain generator lifecycle: created → running → suspended → exhausted?
- [ ] Can you explain why generators are essential for large data processing?
- [ ] Can you chain generators into a lazy processing pipeline?
- [ ] Can you explain the iterator exhaustion problem and how to handle it?
- [ ] Can you use `yield from` for delegation?
- [ ] Can you design a class that is iterable but creates fresh iterators each time?

---

*Previous: [Part 11 — Comprehensions](part_11_comprehensions.md) | Next: [Part 13 — Exception Handling](part_13_exception_handling.md)*
