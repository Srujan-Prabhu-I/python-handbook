# Part 17: Functional Python

> **After Part 16** you know classes. Many pipelines are **pipelines of functions** — map, filter, reduce, and composition mirror Spark and Unix thinking.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Functions, lambdas, closures | 10 |
| Comprehensions and generators | 11–12 |

---

## Learning Objectives

1. Use `map`, `filter`, `reduce` and know when comprehensions win  
2. Compose functions for ETL stages  
3. Write **higher-order functions**  
4. Connect functional style to **PySpark** transforms (**Part 23**)  
5. Build a small NexusMart transform pipeline with `functools.reduce`  

---

## 17.1 `map()`

### Formal Definition

`map(function, iterable)` applies a function to every element of an iterable, returning a **lazy iterator**.

```python
# Apply transformation to every element
numbers = [1, 2, 3, 4, 5]
squared = map(lambda x: x**2, numbers)
print(list(squared))    # [1, 4, 9, 16, 25]

# map with multiple iterables
a = [1, 2, 3]
b = [10, 20, 30]
sums = list(map(lambda x, y: x + y, a, b))    # [11, 22, 33]

# map with named function
def clean_name(name):
    return name.strip().title()

raw_names = ["  alice  ", "BOB  ", "  charlie"]
clean_names = list(map(clean_name, raw_names))  # ['Alice', 'Bob', 'Charlie']
```

### `map()` vs List Comprehension

```python
# These are equivalent:
list(map(str.upper, words))              # Functional
[w.upper() for w in words]              # Comprehension — usually preferred

# map is cleaner when you already have a named function
list(map(int, string_numbers))           # Cleaner: map(int, ...)
[int(x) for x in string_numbers]        # Noisier
```

---

## 17.2 `filter()`

### Formal Definition

`filter(function, iterable)` returns a lazy iterator of elements for which the function returns truthy.

```python
numbers = [1, -2, 3, -4, 5, -6]
positives = list(filter(lambda x: x > 0, numbers))   # [1, 3, 5]

# filter with None — removes falsy values
mixed = [0, 1, '', 'hello', None, True, [], [1]]
truthy = list(filter(None, mixed))       # [1, 'hello', True, [1]]

# Equivalent comprehension (usually preferred)
positives = [x for x in numbers if x > 0]
```

---

## 17.3 `reduce()`

### Formal Definition

`reduce(function, iterable, initializer)` applies a function cumulatively to elements, reducing the iterable to a single value.

```python
from functools import reduce

# Sum of all elements
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda acc, x: acc + x, numbers)     # 15

# How it works step by step:
# Step 1: acc=1, x=2 → 3
# Step 2: acc=3, x=3 → 6
# Step 3: acc=6, x=4 → 10
# Step 4: acc=10, x=5 → 15

# With initializer
total = reduce(lambda acc, x: acc + x, numbers, 100)  # 115

# Practical: flatten list of lists
nested = [[1, 2], [3, 4], [5]]
flat = reduce(lambda acc, x: acc + x, nested, [])     # [1, 2, 3, 4, 5]

# Practical: build dict from pairs
pairs = [("a", 1), ("b", 2), ("c", 3)]
d = reduce(lambda acc, pair: {**acc, pair[0]: pair[1]}, pairs, {})
# {'a': 1, 'b': 2, 'c': 3}
```

### When to Use `reduce()` vs Built-ins

```python
# ❌ Don't use reduce when a built-in exists
reduce(lambda a, b: a + b, numbers)    # Use sum(numbers)
reduce(lambda a, b: a if a > b else b, numbers)  # Use max(numbers)

# ✅ Use reduce for custom aggregations
reduce(lambda acc, r: acc | r['tags'], records, set())  # Collect all tags
```

---

## 17.4 Higher-Order Functions

### Formal Definition

A **higher-order function** is a function that takes a function as an argument OR returns a function as a result.

```python
# Takes function as argument
def apply_to_all(func, data):
    return [func(item) for item in data]

apply_to_all(str.upper, ["hello", "world"])   # ["HELLO", "WORLD"]

# Returns function
def make_validator(min_val, max_val):
    def validate(value):
        return min_val <= value <= max_val
    return validate

is_valid_age = make_validator(0, 120)
is_valid_score = make_validator(0, 100)

is_valid_age(25)       # True
is_valid_score(150)    # False
```

---

## 17.5 Functional Pipelines

```python
from functools import reduce

def pipeline(*functions):
    """Create a pipeline that applies functions left to right."""
    def pipe(data):
        return reduce(lambda result, func: func(result), functions, data)
    return pipe

# Define individual transformations
def extract_names(records):
    return [r['name'] for r in records]

def clean_names(names):
    return [n.strip().title() for n in names]

def remove_duplicates(names):
    return list(dict.fromkeys(names))

def sort_names(names):
    return sorted(names)

# Compose into pipeline
process_names = pipeline(
    extract_names,
    clean_names,
    remove_duplicates,
    sort_names,
)

records = [
    {"name": "  alice  "}, {"name": "BOB"}, 
    {"name": "  alice"}, {"name": "charlie"},
]
result = process_names(records)   # ['Alice', 'Bob', 'Charlie']
```

### Data Engineering: ETL Pipeline

```python
def create_etl_pipeline(source_config, dest_config):
    """Build a functional ETL pipeline."""
    
    def extract(config):
        def _extract(_):
            return read_from_source(config)
        return _extract
    
    def transform(rules):
        def _transform(records):
            result = records
            for rule in rules:
                result = [rule(r) for r in result if r is not None]
            return result
        return _transform
    
    def load(config):
        def _load(records):
            write_to_dest(config, records)
            return len(records)
        return _load
    
    return pipeline(
        extract(source_config),
        transform([clean_record, validate_record, enrich_record]),
        load(dest_config),
    )
```

---

## Summary

| Function | Purpose | Returns | Preferred Alternative |
|---|---|---|---|
| `map()` | Transform each element | Lazy iterator | List comprehension |
| `filter()` | Keep elements matching predicate | Lazy iterator | List comprehension with `if` |
| `reduce()` | Aggregate to single value | Single value | Built-in (`sum`, `max`) when possible |

## Worked Example: Functional NexusMart Revenue

```python
from functools import reduce
from nexusmart import ORDERS

def is_completed(o):
    return o["status"] == "completed"

def line_total(o):
    return o["qty"] * o["unit_price"]

completed = filter(is_completed, ORDERS)
totals = map(line_total, completed)
revenue = reduce(lambda a, b: a + b, totals, 0.0)
```

Prefer `sum(...)` here in production — `reduce` teaches the aggregation pattern Spark uses.

---

## Practice Problems

1. `map(str.upper, names)` vs comprehension — when equal?  
2. Compose `strip → title → lower_email` with one nested call or `pipe` helper.  
3. `filter` orders with `unit_price > 100`.  
4. `reduce` to find max order line total.  

---

## What's Next

**Part 18: Memory and Performance** — Big-O and when structures matter.

---

## Revision Checklist

- [ ] Can you use `map()`, `filter()`, `reduce()` with examples?
- [ ] Can you explain when comprehensions are preferred over `map`/`filter`?
- [ ] Can you build a functional pipeline composing multiple functions?
- [ ] Can you write higher-order functions (accept/return functions)?
- [ ] Can you explain what "first-class functions" means practically?

---

*Previous: [Part 16 — Object-Oriented Programming](part_16_oop.md) | Next: [Part 18 — Python Memory and Performance](part_18_memory_performance.md)*
