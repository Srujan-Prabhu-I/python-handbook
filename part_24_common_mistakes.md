# Part 24: Common Python Mistakes

> **After Part 23** you know the roadmap. This chapter collects **production bugs** — each tied to a mental model correction from earlier parts. Treat it as a pre-interview audit.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Full handbook Parts 0–23 | — |

---

## Learning Objectives

1. Recognize the **top 11** Python footguns in code review  
2. Map each bug to the **correct mental model**  
3. Fix bugs in NexusMart-style snippets  
4. Explain bugs in **interview** format (symptom → cause → fix)  

---

> **Every mistake below is a real bug that production Python code has suffered from.** Understanding these mistakes deeply will save you hours of debugging.

---

## 24.1 Mutable Default Arguments

### The Bug

```python
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("a"))    # ['a']
print(add_item("b"))    # ['a', 'b']  ← BUG! Expected ['b']
print(add_item("c"))    # ['a', 'b', 'c']
```

### Why It Happens

Default values are evaluated **once** at function definition time (when `def` executes), not each time the function is called. The same list object is shared across all calls.

### The Fix

```python
def add_item(item, items=None):
    if items is None:
        items = []        # New list created each call
    items.append(item)
    return items
```

---

## 24.2 Shallow vs Deep Copy

### The Bug

```python
original = [[1, 2], [3, 4]]
copy = original.copy()          # Shallow copy!

copy[0].append(99)
print(original)                 # [[1, 2, 99], [3, 4]] ← BUG!
```

### Why It Happens

`.copy()` creates a new outer list, but the inner lists are the **same objects**. Both lists share the same inner lists.

### The Fix

```python
import copy
deep = copy.deepcopy(original)  # Recursively copies all nested objects
```

### When to Use What

| Method | What it copies | Use when |
|---|---|---|
| `=` (assignment) | Nothing — same object | You want an alias |
| `.copy()` / `[:]` | Top-level only | Flat structures (no nesting) |
| `copy.deepcopy()` | Everything recursively | Nested structures |

---

## 24.3 `append()` Returning None

### The Bug

```python
result = [1, 2, 3].append(4)
print(result)                    # None ← BUG!

sorted_list = [3, 1, 2].sort()
print(sorted_list)               # None ← BUG!
```

### Why It Happens

In-place mutation methods (`append`, `sort`, `reverse`, `extend`, `insert`, `remove`, `clear`) return `None` by design — to signal that the operation modified the object rather than creating a new one.

### The Fix

```python
# Mutation: modify the object, ignore return value
lst = [1, 2, 3]
lst.append(4)           # Returns None, but lst is now [1, 2, 3, 4]

# Creation: use functions that return new objects
sorted_list = sorted([3, 1, 2])     # Returns new list: [1, 2, 3]
reversed_list = list(reversed([1, 2, 3]))  # Returns new list: [3, 2, 1]
```

---

## 24.4 Identity vs Equality

### The Bug

```python
a = 300
b = 300
print(a is b)           # False (usually) — they're different objects!
# But...
a = 100
b = 100
print(a is b)           # True — integer interning makes this True
```

### The Fix

```python
# ALWAYS use == for value comparison
if a == b:              # ✅ Correct
    print("Equal")

# ONLY use 'is' for None, True, False, sentinels
if result is None:      # ✅ Correct
    handle_missing()
```

---

## 24.5 Variable Aliasing

### The Bug

```python
a = [1, 2, 3]
b = a                   # b is NOT a copy — it's an alias!
b.append(4)
print(a)                # [1, 2, 3, 4] ← Surprise!
```

### The Fix

```python
b = a.copy()            # Create actual copy
b.append(4)
print(a)                # [1, 2, 3] — unaffected
```

---

## 24.6 Iterator Exhaustion

### The Bug

```python
numbers = (x**2 for x in range(5))

total = sum(numbers)    # 30 ✅
average = sum(numbers) / 5  # 0.0 ← BUG! Generator exhausted!
```

### The Fix

```python
# Option 1: Convert to list (if fits in memory)
numbers = list(x**2 for x in range(5))
total = sum(numbers)
average = sum(numbers) / len(numbers)

# Option 2: Recreate the generator
def make_squares():
    return (x**2 for x in range(5))

total = sum(make_squares())
average = sum(make_squares()) / 5
```

---

## 24.7 Scope Issues

### The Bug: `UnboundLocalError`

```python
count = 0

def increment():
    count += 1          # UnboundLocalError!
    return count
```

### Why It Happens

Python sees `count = ...` inside the function and treats `count` as **local** for the **entire** function — even before the assignment line.

### The Fix

```python
count = 0

def increment():
    global count        # Declare intent to use global
    count += 1
    return count
```

---

## 24.8 Shadowing Built-in Names

### The Bug

```python
# Overwriting built-in names
list = [1, 2, 3]           # Shadows the built-in 'list' type!
dict = {"a": 1}             # Shadows the built-in 'dict' type!
id = 42                     # Shadows the built-in 'id' function!
type = "user"               # Shadows the built-in 'type' function!

# Later...
new_list = list(range(5))   # TypeError: 'list' object is not callable
```

### The Fix

```python
# Use descriptive names instead
my_list = [1, 2, 3]
user_dict = {"a": 1}
user_id = 42
record_type = "user"
```

### Common Names to Never Shadow

`list`, `dict`, `set`, `tuple`, `str`, `int`, `float`, `bool`, `type`, `id`, `input`, `print`, `len`, `range`, `map`, `filter`, `sum`, `min`, `max`, `open`, `file`, `format`

---

## 24.9 Late Binding in Closures

### The Bug

```python
functions = []
for i in range(5):
    functions.append(lambda: i)

print([f() for f in functions])     # [4, 4, 4, 4, 4] ← All return 4!
```

### Why It Happens

The lambda captures the **variable** `i`, not its **value**. By the time the lambdas execute, the loop has finished and `i` is `4`.

### The Fix

```python
functions = []
for i in range(5):
    functions.append(lambda i=i: i)  # Capture VALUE via default arg

print([f() for f in functions])     # [0, 1, 2, 3, 4] ✅
```

---

## 24.10 String Concatenation in Loops

### The Bug (Performance)

```python
# O(n²) — creates a new string every iteration
result = ""
for word in ten_thousand_words:
    result += word + " "
```

### The Fix

```python
# O(n) — single join operation
result = " ".join(ten_thousand_words)
```

---

## 24.11 Common Data Engineering Bugs

### Bug: Not Closing Database Connections

```python
# ❌ BUG — connection leaks
conn = connect_to_db()
data = conn.query("SELECT * FROM users")
# If an exception occurs here, conn is never closed!

# ✅ FIX — context manager
with connect_to_db() as conn:
    data = conn.query("SELECT * FROM users")
# Connection always closed
```

### Bug: Loading Entire File Into Memory

```python
# ❌ BUG — OOM for large files
with open("10GB_file.csv") as f:
    data = f.read()                    # 10 GB in memory!

# ✅ FIX — process line by line
with open("10GB_file.csv") as f:
    for line in f:                     # One line at a time
        process(line)
```

### Bug: Not Handling NaN/None in Data

```python
# ❌ BUG — NaN comparisons are always False
data = [1.0, float('nan'), 3.0]
has_two = 2.0 in data                  # Fine
has_nan = float('nan') in data         # False! NaN != NaN

# ✅ FIX
import math
has_nan = any(math.isnan(x) for x in data if isinstance(x, float))
```

### Bug: Modifying Dict During Iteration

```python
# ❌ BUG — RuntimeError
d = {"a": 1, "b": 2, "c": 3}
for key in d:
    if d[key] < 2:
        del d[key]                     # RuntimeError: dictionary changed size

# ✅ FIX — iterate over a copy of keys
for key in list(d.keys()):
    if d[key] < 2:
        del d[key]

# ✅ FIX — dict comprehension
d = {k: v for k, v in d.items() if v >= 2}
```

---

## Quick Reference: Bugs and Fixes

| Bug | Fix |
|---|---|
| Mutable default args | Use `None` sentinel |
| Shallow copy of nested data | Use `copy.deepcopy()` |
| `append()` returning None | Don't assign the result |
| `is` instead of `==` | Use `==` for values; `is` only for None |
| Variable aliasing | Use `.copy()` or `deepcopy()` |
| Iterator exhaustion | Convert to list or recreate generator |
| `UnboundLocalError` | Use `global` or `nonlocal` keyword |
| Shadowing builtins | Use descriptive names |
| Late binding closures | Capture with default arg `i=i` |
| String concat in loops | Use `"".join()` |

---

## Practice Problems

1. Spot the bug: `backup = original` then mutate `backup`.  
2. Fix closure: `[lambda: i for i in range(3)]` printing all 3s.  
3. Explain iterator exhaustion with `gen = (x for x in data)` used twice.  
4. Code review: `if user_id is 1000:` — what's wrong?  

---

## Interview Questions

**Beginner:** Mutable default argument — cause and fix?  

**Intermediate:** Shallow copy nested list — demonstrate with diagram.  

**Advanced:** Why `except Exception: pass` fails audits.  

---

## What's Next

**Part 25: Final Master Revision** — cheat sheets, interview bank, 30-day plan.

---

*Previous: [Part 23 — Python Before Spark](part_23_python_before_spark.md) | Next: [Part 25 — Final Master Revision](part_25_final_master_revision.md)*
