# Part 18: Python Memory and Performance

> **After Part 17** you write clear logic. At scale, **memory and Big-O** decide whether a job finishes. Here you connect the handbook's internals to performance choices.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Collections complexity tables | 7 |
| Generators vs lists | 11–12 |
| Reference model, GC | 3 |

---

## Learning Objectives

1. Explain **stack vs heap** at a high level  
2. Use **Big-O** tables for list, dict, set, str operations  
3. Choose structures for **lookup vs scan** workloads  
4. Profile with mindset (not tool obsession)  
5. Size a NexusMart batch job's memory footprint  

---

## 18.1 Stack vs Heap

### Formal Definition

Python's memory is divided into two regions:

- **Stack**: Stores function call frames (local variable names and references). LIFO (Last In, First Out).
- **Heap**: Stores all Python objects. Managed by the garbage collector.

```text
      CALL STACK (LIFO)                           HEAP MEMORY (Managed by GC)
+---------------------------+             +---------------------------------+
| Frame 3: inner_func()     |             |                                 |
|   result -----------------------------> [ int object: 42 ]                |
|   temp -------------------------------> [ str object: "hello" ]           |
+---------------------------+             |                                 |
| Frame 2: outer_func()     |       .---> [ list object: [1, 2, 3] ]        |
|   data -------------------'      /      |                                 |
|   count ------------------------------> [ int object: 10 ]                |
+---------------------------+     /       |                                 |
| Frame 1: main / module    |    /        |                                 |
|   x ----------------------------------> [ dict object: {"a": 1} ]         |
|   my_list --------------------'         +---------------------------------+
+---------------------------+
```

### Key Differences

| Aspect | Stack | Heap |
|---|---|---|
| **Stores** | Function frames, variable names, references | All Python objects |
| **Management** | Automatic (push/pop with function calls) | Garbage collected |
| **Speed** | Very fast | Slower (dynamic allocation) |
| **Size** | Limited (recursion limit ~1000) | Limited by system RAM |
| **Lifetime** | Until function returns | Until no references remain |

```python
def outer():
    x = [1, 2, 3]          # x (name) → Stack | [1,2,3] (object) → Heap
    y = "hello"             # y (name) → Stack | "hello" (object) → Heap
    inner(x)                # New frame pushed to stack

def inner(data):
    z = data[0]             # z (name) → Stack | int(1) (object) → Heap
    return z                # inner's frame popped from stack
```

---

## 18.2 Object Lifecycle

```python
import sys

# 1. CREATION — object allocated on heap
obj = [1, 2, 3]
print(sys.getrefcount(obj))    # 2 (obj + getrefcount's temporary ref)

# 2. USE — referenced by one or more names
alias = obj                     # refcount = 3
container = [obj]               # refcount = 4

# 3. DEALLOCATION — refcount drops to 0
del alias                       # refcount = 3
container.pop()                 # refcount = 2
del obj                         # refcount = 1 (getrefcount arg)
# When last reference disappears → object is deallocated
```

---

## 18.3 Memory Allocation

### Object Sizes

```python
import sys

# Primitive types
print(sys.getsizeof(0))           # 28 bytes
print(sys.getsizeof(1))           # 28 bytes
print(sys.getsizeof(3.14))        # 24 bytes
print(sys.getsizeof(True))        # 28 bytes
print(sys.getsizeof(None))        # 16 bytes

# Strings
print(sys.getsizeof(""))          # 49 bytes (overhead)
print(sys.getsizeof("hello"))     # 54 bytes (49 + 5)

# Collections (empty)
print(sys.getsizeof([]))          # 56 bytes
print(sys.getsizeof(()))          # 40 bytes
print(sys.getsizeof(set()))       # 216 bytes
print(sys.getsizeof({}))          # 64 bytes

# Collections grow
print(sys.getsizeof([1,2,3]))     # 88 bytes
print(sys.getsizeof(list(range(1000))))  # 8856 bytes
```

### Memory Optimization Tips

```python
# 1. Use generators for large sequences
# ❌ 8 MB in memory
big_list = [x**2 for x in range(1_000_000)]
# ✅ ~200 bytes
big_gen = (x**2 for x in range(1_000_000))

# 2. Use __slots__ to reduce instance memory
class WithoutSlots:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class WithSlots:
    __slots__ = ('x', 'y')
    def __init__(self, x, y):
        self.x = x
        self.y = y

print(sys.getsizeof(WithoutSlots(1, 2).__dict__))  # 104 bytes (dict overhead)
# WithSlots has no __dict__ — saves ~100 bytes per instance

# 3. Use tuples instead of lists for fixed data
# tuple: 64 bytes for 3 elements
# list: 88 bytes for 3 elements

# 4. Delete large objects when done
del large_dataframe
import gc
gc.collect()
```

---

## 18.4 Time Complexity — Big O Analysis

### Formal Definition

**Big O notation** describes the **upper bound** of an algorithm's growth rate as input size increases.

### Common Complexities

| Big O | Name | Example | 1,000 elements | 1,000,000 elements |
|---|---|---|---|---|
| O(1) | Constant | Dict lookup, list index | 1 | 1 |
| O(log n) | Logarithmic | Binary search | 10 | 20 |
| O(n) | Linear | List scan, single loop | 1,000 | 1,000,000 |
| O(n log n) | Linearithmic | Sorting (Timsort) | 10,000 | 20,000,000 |
| O(n²) | Quadratic | Nested loops | 1,000,000 | 10¹² (infeasible!) |
| O(2ⁿ) | Exponential | All subsets | 10³⁰⁰ | ∞ |

---

## 18.5 Complexity Tables for Python Data Structures

### List Complexity

| Operation | Average | Worst | Notes |
|---|---|---|---|
| `lst[i]` | O(1) | O(1) | Direct array access |
| `lst.append(x)` | O(1)* | O(n) | Amortized O(1) |
| `lst.insert(0, x)` | **O(n)** | O(n) | Shifts all elements |
| `lst.pop()` | O(1) | O(1) | Remove from end |
| `lst.pop(0)` | **O(n)** | O(n) | Shifts all elements |
| `x in lst` | **O(n)** | O(n) | Linear scan |
| `lst.sort()` | O(n log n) | O(n log n) | Timsort |
| `lst[i:j]` | O(j-i) | O(n) | Creates new list |
| `lst.extend(other)` | O(k) | O(k) | k = len(other) |
| `len(lst)` | O(1) | O(1) | Stored attribute |
| `min(lst)` / `max(lst)` | O(n) | O(n) | Must scan all |

### Dict Complexity

| Operation | Average | Worst |
|---|---|---|
| `d[key]` | O(1) | O(n) |
| `d[key] = value` | O(1) | O(n) |
| `del d[key]` | O(1) | O(n) |
| `key in d` | O(1) | O(n) |
| `d.keys()` | O(1) | O(1) |
| `for k in d` | O(n) | O(n) |

### Set Complexity

| Operation | Average | Worst |
|---|---|---|
| `x in s` | O(1) | O(n) |
| `s.add(x)` | O(1) | O(n) |
| `s.remove(x)` | O(1) | O(n) |
| `s1 \| s2` (union) | O(len(s1)+len(s2)) | — |
| `s1 & s2` (intersection) | O(min(len(s1),len(s2))) | — |
| `s1 - s2` (difference) | O(len(s1)) | — |

### String Complexity

| Operation | Average |
|---|---|
| `s[i]` | O(1) |
| `s + t` | O(len(s) + len(t)) |
| `s * n` | O(n * len(s)) |
| `substr in s` | O(n * m) |
| `s.split()` | O(n) |
| `"".join(lst)` | O(total length) |

---

## 18.6 Practical Performance Patterns

### Pattern 1: Use the Right Data Structure

```python
# ❌ O(n) membership testing
if user_id in users_list:         # Scans entire list
    process()

# ✅ O(1) membership testing
if user_id in users_set:          # Hash lookup
    process()

# ❌ O(n) lookups by key
for user in users_list:
    if user['id'] == target_id:
        return user

# ✅ O(1) lookups by key
users_by_id = {u['id']: u for u in users_list}  # Build once
return users_by_id.get(target_id)                 # O(1) forever
```

### Pattern 2: Avoid String Concatenation in Loops

```python
# ❌ O(n²)
result = ""
for s in strings:
    result += s

# ✅ O(n)
result = "".join(strings)
```

### Pattern 3: Use Generators for Large Data

```python
# ❌ Loads everything into memory
all_records = [process(r) for r in read_file("100GB.csv")]

# ✅ Processes one at a time
for record in (process(r) for r in read_file("100GB.csv")):
    write(record)
```

### Pattern 4: `lru_cache` for Expensive Computations

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def expensive_lookup(key):
    """Cache results of expensive database/API lookups."""
    return database.query(key)

# First call: hits database. Subsequent calls with same key: returns cached result.
```

---

## Summary

| Concept | Key Takeaway |
|---|---|
| **Stack vs Heap** | Stack = names/frames; Heap = all objects; GC manages heap |
| **Object Sizes** | Even `int(0)` is 28 bytes; Python has high per-object overhead |
| **Big O** | O(1) dict/set lookup vs O(n) list search — choose data structures wisely |
| **Generators** | O(1) memory for processing large datasets |
| **String join** | O(n) vs O(n²) for concatenation in loops |
| **lru_cache** | Cache expensive computations automatically |

## Practice Problems

1. Compare memory: `list(range(10**6))` vs `range(10**6)` in `sys.getsizeof`.  
2. Why is `if x in huge_list` slow but `in huge_set` fast?  
3. Estimate Big-O for nested loop over `ORDERS` × `CUSTOMERS`.  

---

## What's Next

**Part 19: Advanced Python** — itertools, pathlib, datetime, typing.

---

## Revision Checklist

- [ ] Can you explain how Python uses stack and heap memory?
- [ ] Can you compare memory usage of different data types?
- [ ] Can you analyze the time complexity of common operations?
- [ ] Can you choose the right data structure based on complexity requirements?
- [ ] Can you identify and fix O(n²) patterns in data processing code?
- [ ] Can you use `__slots__`, generators, and `lru_cache` for optimization?

---

*Previous: [Part 17 — Functional Python](part_17_functional_python.md) | Next: [Part 19 — Advanced Python](part_19_advanced_python.md)*
