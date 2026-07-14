# Part 3: Variables, Objects, and References

> **The most important chapter in the foundations track.** Everything in Parts 7–25 assumes you believe: **names are labels, objects live on the heap, assignment is binding.**

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Python runs via bytecode / PVM | 2 |
| Basic assignment and `print` | 0–1 |

**Not in this chapter:** full type catalog (**4**), collection hash tables (**7**).

---

## Learning Objectives

1. Draw names pointing to objects  
2. Separate **rebinding** from **mutation**  
3. Use `==` vs `is` correctly  
4. Explain refcount + generational GC  
5. Avoid mutable default argument bugs  

---

## 3.1 Variables in Python

### Formal Definition

A **variable** in Python is a **name** (or label) that refers to (points to) an object in memory. It is **not** a container or box that holds a value.

### ⚠️ The Most Important Mental Model Correction

> **❌ Wrong Mental Model (from C/Java thinking)**:
> "A variable is a named box in memory that stores a value. `x = 42` puts the value 42 into the box named `x`."
>
> **✅ Correct Mental Model (Python reality)**:
> "A variable is a name tag (label) attached to an object. `x = 42` creates an `int` object with value 42 in memory, then attaches the label `x` to it."

> **Why Beginners Get Confused**:
> In C, `int x = 42` allocates a fixed-size memory slot on the stack and stores the bit pattern for 42. In Python, `x = 42` creates a full `int` object on the heap (with type info, reference count, and value), then makes the name `x` point to it. The name and the object are separate entities.

![Memory Reference Model](diagrams/memory_reference_model.png)

### Implications of the Label Model

```python
a = [1, 2, 3]       # Create list object, attach label 'a'
b = a                # Attach ANOTHER label 'b' to the SAME object

b.append(4)          # Mutate the object through label 'b'
print(a)             # [1, 2, 3, 4] — 'a' sees the change!
# BOTH names point to the SAME object
```

**This behavior is impossible to understand with the "box" mental model.** If `a` and `b` were separate boxes, changing `b` wouldn't affect `a`. But since they're both labels attached to the same object, mutating the object through either label is visible through both.

---

## 3.2 Names and Bindings

### Formal Definition

**Name binding** is the association between a name (variable) and an object. The `=` operator creates or updates a binding.

### Operations That Create Bindings

| Operation | Example | What Happens |
|---|---|---|
| **Assignment** | `x = 42` | Binds name `x` to int object 42 |
| **Function definition** | `def f(): ...` | Binds name `f` to a function object |
| **Class definition** | `class C: ...` | Binds name `C` to a class object |
| **Import** | `import os` | Binds name `os` to the module object |
| **for loop** | `for x in items:` | Rebinds `x` to each element |
| **with statement** | `with open(f) as fh:` | Binds `fh` to the context manager |
| **Function parameters** | `def f(x):` | Binds parameter name `x` to argument |
| **Exception handling** | `except ValueError as e:` | Binds `e` to the exception object |

### Rebinding vs Mutating

This is a **critical** distinction:

```python
# REBINDING — making the name point to a different object
x = 10        # x → int(10)
x = 20        # x → int(20)  [int(10) may be garbage collected]

# MUTATING — changing the object itself (only possible with mutable objects)
lst = [1, 2]  # lst → list([1, 2])
lst.append(3) # lst → list([1, 2, 3])  [SAME object, modified in-place]
```

### The `del` Statement

`del` removes a **name binding**, not the object itself:

```python
x = [1, 2, 3]
y = x           # y also points to the same list
del x           # Removes the name 'x'; does NOT delete the list
print(y)        # [1, 2, 3] — the object still exists because y references it
```

---

## 3.3 Objects

### Formal Definition

In Python, **everything is an object**. Every value — integers, strings, functions, classes, modules, even `None` — is an object stored in heap memory.

### The Three Properties of Every Object

Every Python object has exactly three properties:

| Property | Description | How to Access |
|---|---|---|
| **Identity** | Unique integer identifying the object (memory address in CPython) | `id(obj)` |
| **Type** | The class/type of the object, determines what operations are valid | `type(obj)` |
| **Value** | The data the object holds | Access the object directly |

```python
x = 42

print(id(x))       # 140234567890 (unique identity — memory address in CPython)
print(type(x))     # <class 'int'>
print(x)           # 42 (value)
```

### Object Structure in CPython (C level)

Every CPython object is a C struct that starts with:

```c
typedef struct {
    Py_ssize_t ob_refcnt;    // Reference count (for garbage collection)
    PyTypeObject *ob_type;    // Pointer to the type object
} PyObject;
```

This means **every** Python object — even a simple integer — carries:
- A reference count (8 bytes)
- A type pointer (8 bytes)
- The actual value data

This is why Python integers use 28+ bytes, while C integers use 4 bytes.

### Everything is an Object — Proof

```python
# Functions are objects
def greet(name):
    return f"Hello {name}"

print(type(greet))          # <class 'function'>
print(id(greet))            # some integer
greet.custom_attr = "test"  # You can add attributes to function objects!

# Classes are objects
print(type(int))            # <class 'type'>
print(type(type))           # <class 'type'> — type is its own type!

# Modules are objects
import os
print(type(os))             # <class 'module'>

# None is an object
print(type(None))           # <class 'NoneType'>
print(id(None))             # Always the same id — there's only ONE None object
```

---

## 3.4 References

### Formal Definition

A **reference** is the connection (pointer) from a name to an object. When you write `x = 42`, Python creates a reference from the name `x` to the `int(42)` object.

### Multiple References to One Object

```python
a = [1, 2, 3]
b = a            # b is ANOTHER reference to the SAME object
c = a            # c is yet ANOTHER reference

# All three names reference the EXACT same object
print(id(a) == id(b) == id(c))  # True
```

### ⚠️ The Aliasing Trap

> **❌ Wrong Mental Model**: "`b = a` copies the list into a new variable `b`."
>
> **✅ Correct Mental Model**: "`b = a` makes `b` point to the same list object that `a` points to. No copy is made."
>
> **Why Beginners Get Confused**: In many mental models (and in languages like Go for simple types), assignment creates a copy. In Python, assignment **never** copies objects. It only creates a new reference.

```python
# The aliasing trap in action
a = [1, 2, 3]
b = a              # Aliasing — NOT copying!

b.append(4)
print(a)           # [1, 2, 3, 4]  ← Surprise!

# To actually COPY:
c = a.copy()       # Shallow copy
d = list(a)        # Another way to shallow copy
e = a[:]           # Slice copy

import copy
f = copy.deepcopy(a)  # Deep copy (for nested structures)
```

---

## 3.5 Assignment

### What Assignment Actually Does

The statement `x = value` does two things:
1. Evaluates the right side to get an object (or creates one)
2. Binds the name on the left side to that object

### Assignment with Immutable vs Mutable Objects

```python
# With IMMUTABLE objects (int, str, tuple)
a = 10
b = a          # b → int(10)
b = 20         # b → int(20), a is UNCHANGED

print(a)       # 10 — unaffected
print(b)       # 20

# With MUTABLE objects (list, dict, set)
a = [1, 2, 3]
b = a          # b → same list as a
b.append(4)    # Mutates the shared object

print(a)       # [1, 2, 3, 4] — AFFECTED!
print(b)       # [1, 2, 3, 4]
```

### Augmented Assignment

```python
# With immutables — creates NEW object
x = 5
print(id(x))    # id_1
x += 3          # Equivalent to: x = x + 3 → creates new int(8)
print(id(x))    # id_2 (DIFFERENT — new object)

# With mutables — may mutate IN-PLACE
lst = [1, 2]
print(id(lst))  # id_1
lst += [3, 4]   # Equivalent to: lst.__iadd__([3, 4]) → mutates in place
print(id(lst))  # id_1 (SAME — mutated in place)
```

### Multiple Assignment

```python
# Simultaneous assignment
a, b, c = 1, 2, 3

# Swap without temp variable
a, b = b, a    # Python evaluates the right side first, then binds

# Extended unpacking
first, *rest = [1, 2, 3, 4, 5]
# first = 1, rest = [2, 3, 4, 5]

head, *middle, tail = [1, 2, 3, 4, 5]
# head = 1, middle = [2, 3, 4], tail = 5
```

---

## 3.6 Identity vs Equality

### Formal Definition

- **Identity** (`is`): Tests whether two names refer to the **same object** in memory.
- **Equality** (`==`): Tests whether two objects have the **same value**.

### ⚠️ Critical Mental Model Correction

> **❌ Wrong Mental Model**: "`is` and `==` are interchangeable for comparing values."
>
> **✅ Correct Mental Model**: "`==` compares values (what objects contain). `is` compares identity (whether they are literally the same object in memory). Use `==` for value comparison; use `is` only for `None`, `True`, `False`, and sentinel objects."
>
> **Why Beginners Get Confused**: Integer interning (discussed below) makes `is` seem to work like `==` for small numbers, leading to bugs when numbers get larger.

```python
# Equality (==) — SAME VALUE, different objects
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)       # True — same value
print(a is b)       # False — different objects in memory
print(id(a) == id(b))  # False

# Identity (is) — SAME OBJECT
c = a
print(a is c)       # True — same object
print(id(a) == id(c))  # True
```

### When to Use `is` vs `==`

| Use `is` for | Use `==` for |
|---|---|
| `x is None` | Comparing values: `x == 42` |
| `x is True` / `x is False` (rare) | Comparing strings: `name == "Alice"` |
| Checking singleton sentinel objects | Comparing collections: `list1 == list2` |
| Never for numbers or strings! | Everything else |

---

## 3.7 `id()`

### Formal Definition

`id(obj)` returns an integer that is guaranteed to be **unique and constant** for an object during its lifetime. In CPython, this is the **memory address** of the object.

```python
x = [1, 2, 3]
print(id(x))        # e.g., 140234567890
print(hex(id(x)))   # e.g., 0x7f8b12345678 (hexadecimal memory address)
```

### Important Properties

| Property | Detail |
|---|---|
| **Unique** | No two simultaneously existing objects have the same `id` |
| **Constant** | An object's `id` never changes during its lifetime |
| **Reusable** | After an object is garbage collected, its `id` may be reused |
| **CPython-specific** | The relationship between `id` and memory address is a CPython implementation detail |

---

## 3.8 `is` vs `==`

### Deep Comparison

```python
# Case 1: Small integers (interned)
a = 256
b = 256
print(a is b)    # True — same object (integer interning)
print(a == b)    # True — same value

# Case 2: Large integers (not interned)
a = 257
b = 257
print(a is b)    # False — different objects (MAY be True in some contexts)
print(a == b)    # True — same value

# Case 3: Strings
a = "hello"
b = "hello"
print(a is b)    # True — string interning (simple strings)
print(a == b)    # True

# Case 4: Lists (never interned)
a = [1, 2, 3]
b = [1, 2, 3]
print(a is b)    # False — ALWAYS different objects
print(a == b)    # True — same value
```

### The Cardinal Rule

```python
# ✅ CORRECT: Use 'is' for None
if result is None:
    handle_missing()

# ❌ WRONG: Use '==' for None
if result == None:    # Works but bad practice — can be overridden by __eq__
    handle_missing()
```

---

## 3.9 Reference Counting

### Formal Definition

**Reference counting** is CPython's primary garbage collection mechanism. Every object maintains a count of how many references point to it. When the count drops to zero, the object is immediately deallocated.

### How Reference Counting Works

```python
import sys

a = [1, 2, 3]           # refcount = 1 (name 'a')
print(sys.getrefcount(a)) # Shows 2 (temporary ref from getrefcount itself)

b = a                    # refcount = 2 (names 'a' and 'b')
c = [a, a]               # refcount = 4 (a, b, c[0], c[1])

del b                    # refcount = 3
c.pop()                  # refcount = 2 (removed one reference from c)
```

### What Increases the Reference Count

| Action | Example | Effect |
|---|---|---|
| Assignment | `b = a` | +1 |
| Adding to container | `my_list.append(a)` | +1 |
| Passing to function | `func(a)` | +1 (during call) |
| Creating alias | `c = a` | +1 |

### What Decreases the Reference Count

| Action | Example | Effect |
|---|---|---|
| `del` statement | `del a` | -1 |
| Reassignment | `a = other` | -1 (for original object) |
| Variable goes out of scope | Function returns | -1 |
| Removing from container | `my_list.remove(a)` | -1 |

---

## 3.10 Garbage Collection

### Beyond Reference Counting

Reference counting alone can't handle **circular references**:

```python
# Circular reference — refcount never reaches 0!
a = []
b = []
a.append(b)    # a → [b]
b.append(a)    # b → [a]

del a          # a's refcount: 1 (still referenced by b[0])
del b          # b's refcount: 1 (still referenced by a[0])
# Both objects have refcount 1, but neither is accessible!
# This is a MEMORY LEAK without generational GC
```

### Generational Garbage Collector

CPython uses a **generational garbage collector** to detect and clean circular references:

| Generation | Contains | Collection Frequency |
|---|---|---|
| **Gen 0** | Newly created objects | Most frequent |
| **Gen 1** | Objects that survived one GC cycle | Less frequent |
| **Gen 2** | Long-lived objects | Least frequent |

**Rationale**: Most objects are short-lived (temporary variables, intermediate results). By collecting Gen 0 frequently, we reclaim memory quickly without scanning all objects.

```python
import gc

# Check GC thresholds
print(gc.get_threshold())    # (700, 10, 10)
# Gen 0 collected every 700 allocations
# Gen 1 collected every 10 Gen 0 collections
# Gen 2 collected every 10 Gen 1 collections

# Manual GC control
gc.collect()                 # Force a full collection
gc.disable()                 # Disable automatic GC (use carefully!)
gc.enable()                  # Re-enable automatic GC
```

### Data Engineering Connections

In long-running data engineering services (API workers, queue consumers, WebSocket handlers):

- **Holding references too long** keeps objects alive: a handler that caches every parsed request body in a module-level `list` will grow memory until the process is restarted.
- **Request-scoped vs process-scoped state**: variables bound during a request should die when the request ends; accidentally storing them on `self.cache` or a global dict causes leaks across thousands of requests.
- **Circular references** in service graphs (e.g., parent/child domain objects pointing at each other) can prevent refcount from reaching zero; generational GC eventually collects them, but memory spikes first.
- **Generators** for streaming responses (large JSON export, log tail endpoint) avoid loading entire payloads into RAM.

**Production mistake:** treating a module-level dict as a “cache” without eviction — it is just a memory leak with extra steps.

---

## 3.11 Integer Interning

### Formal Definition

**Integer interning** is a CPython optimization where small integers (typically -5 to 256) are pre-allocated and cached. Any variable assigned a value in this range points to the same pre-existing object.

### ⚠️ Mental Model Correction

> **❌ Wrong Mental Model**: "`is` works the same as `==` for integers."
>
> **✅ Correct Mental Model**: "`is` checks if two names point to the same object. For integers -5 to 256, CPython caches them, so `is` returns `True`. For larger integers, separate objects may be created, so `is` returns `False` even when values are equal."
>
> **Why Beginners Get Confused**: Testing with small numbers (common in tutorials) makes `is` appear to work like `==` for integers.

```python
# Interned range (-5 to 256)
a = 100
b = 100
print(a is b)    # True — same cached object
print(id(a))     # Same id
print(id(b))     # Same id

# Outside interned range
a = 257
b = 257
print(a is b)    # False (usually) — different objects
print(a == b)    # True — same value

# NEVER rely on integer interning!
# Always use == for value comparison
```

### Why Interning Exists

| Reason | Explanation |
|---|---|
| **Performance** | Small integers are used constantly (loop counters, indices, return codes) |
| **Memory** | Without interning, `for i in range(100)` would create 100 separate int objects per iteration |
| **Pre-allocation** | CPython creates int objects for -5 to 256 at startup |

---

## 3.12 String Interning

### Formal Definition

**String interning** is a CPython optimization where certain strings are cached so that identical strings share the same object in memory.

### Which Strings Are Interned?

| Condition | Interned? | Example |
|---|---|---|
| Strings that look like identifiers | ✅ Yes | `"hello"`, `"my_var"`, `"data"` |
| Strings with spaces or special chars | ❌ No | `"hello world"`, `"foo-bar"` |
| String literals in source code | ✅ Usually | `"constant"` |
| Dynamically created strings | ❌ Usually not | `"hello" + " " + "world"` |
| Strings created with `sys.intern()` | ✅ Always | `sys.intern("any string")` |

```python
import sys

# Automatic interning (identifier-like strings)
a = "hello"
b = "hello"
print(a is b)       # True — interned

# No automatic interning (contains space)
a = "hello world"
b = "hello world"
print(a is b)       # Could be True or False — implementation-dependent
print(a == b)       # True — ALWAYS use == for string comparison

# Manual interning
a = sys.intern("hello world")
b = sys.intern("hello world")
print(a is b)       # True — explicitly interned
```

### Data Engineering Connections

String interning can reduce memory when a service processes many requests with **repeated string values** (HTTP methods, status labels, permission names, enum-like fields):

```python
import sys

# High-traffic API: millions of rows with repeated "completed" / "pending" status strings
statuses = []
for order in large_order_stream:
    # Without interning: each "completed" may be a separate str object
    # With interning: identical status strings can share one object in memory
    statuses.append(sys.intern(order["status"]))
```

**Where you see this in data pipelines:** repeated JSON keys during parsing, Redis key prefixes, role names in authorization checks. Do not rely on interning for correctness — use `==` for value comparison; interning is an optimization only.

---

## Execution Trace: Putting It All Together

Let's trace through a complete example to solidify every concept:

```python
# Line 1
x = 300

# Line 2
y = 300

# Line 3
z = x

# Line 4
x = "hello"

# Line 5
del y
```

### Trace

| Line | Action | Memory State |
|---|---|---|
| `x = 300` | Creates `int(300)` object. Binds name `x` to it. refcount=1 | x → int(300) [rc=1] |
| `y = 300` | Creates **another** `int(300)` object (300 > 256, not interned). Binds `y`. | x → int(300) [rc=1], y → int(300) [rc=1] (different objects!) |
| `z = x` | Binds name `z` to the **same** object `x` points to. refcount increases. | x,z → int(300) [rc=2], y → int(300) [rc=1] |
| `x = "hello"` | Creates `str("hello")`. Rebinds `x` to it. Old int's refcount decreases. | z → int(300) [rc=1], y → int(300) [rc=1], x → str("hello") [rc=1] |
| `del y` | Removes name `y`. int(300) refcount → 0. **Object is deallocated.** | z → int(300) [rc=1], x → str("hello") [rc=1] |

---

## Common Mistakes

### Mistake 1: Assuming Assignment Copies

```python
# BUG
original = [1, 2, 3]
backup = original        # This does NOT copy!
original.append(4)
print(backup)            # [1, 2, 3, 4] — "backup" was modified!

# FIX
backup = original.copy()  # Shallow copy
# OR
import copy
backup = copy.deepcopy(original)  # Deep copy for nested structures
```

### Mistake 2: Using `is` Instead of `==`

```python
# BUG
user_input = int(input("Enter number: "))  # User enters 1000
if user_input is 1000:    # May be False even when value is 1000!
    print("Match!")

# FIX
if user_input == 1000:    # Always works correctly
    print("Match!")
```

### Mistake 3: Not Understanding Mutable Default Arguments

```python
# BUG
def append_to(item, target=[]):  # Default list is created ONCE
    target.append(item)
    return target

print(append_to(1))   # [1]
print(append_to(2))   # [1, 2] — Surprise! Same list reused!

# FIX
def append_to(item, target=None):
    if target is None:
        target = []
    target.append(item)
    return target
```

---

## Best Practices

| Practice | Why |
|---|---|
| Use `==` for value comparison, `is` only for `None` | Avoids interning-dependent bugs |
| Use `.copy()` or `copy.deepcopy()` for true copies | Prevents unintended aliasing |
| Use `None` as default for mutable parameters | Prevents the mutable default argument bug |
| Use `del` to drop references to large objects after a request/batch | Helps long-running workers reclaim memory sooner |
| Understand that `=` is binding, not copying | Fundamental to correct Python reasoning |

---

## Practice Problems

1. Draw memory for `a = [1,2]; b = a; b.append(3)` — what is `a`?  
2. Predict `is` vs `==` for `a=256; b=256` and `a=1000; b=1000` (may vary for large ints).  
3. Implement mutable-default bug + fix with `None` sentinel.  
4. Trace the Part 3 “Execution Trace” example (`x=300`, `y=300`, …) on paper.  
5. Use `sys.getrefcount` on a list before/after `b = a` (remember extra ref from getrefcount).  

---

## Interview Questions

**Beginner:** What happens for `a = b` when `b` is a list? — Another reference; same object; no copy.  

**Intermediate:** `is` vs `==`? — Identity vs value; use `is` only for `None` (and sentinels).  

**Advanced:** Why generational GC if refcount exists? — Refcount cannot free circular references alone.  

---

## Data Engineering Connections

Part 3 is the foundation of **every data engineering bug that “works on my machine” but fails under load**:

- **Request handlers** bind names to objects; confusing binding with copying causes shared state across requests.
- **Service-layer caches** are just references — if two code paths alias the same dict, one mutation corrupts both.
- **Authentication tokens and user objects** compared with `==` (value) vs `is` (identity) — wrong choice breaks security checks or creates subtle leaks.
- **Garbage collection** matters in workers that stay alive for days: circular references in domain models and unbounded module-level lists drive memory growth.
- **Interning** is a micro-optimization for high-traffic APIs parsing repeated enum strings — not a correctness tool.

If you master names, objects, and references here, you can explain Django ORM identity, SQLAlchemy session behavior, and Redis cache staleness later without memorizing framework magic.

---

## Data Engineering Interview Perspective

### Beginner

**Q:** In a FastAPI handler, you do `config = DEFAULT_CONFIG` and then `config["debug"] = True`. Later requests see `debug=True`. Why?

**Expected answer:** `DEFAULT_CONFIG` is a shared mutable object. Assignment creates another reference, not a copy. Mutation affects all references — including the module-level default.

**Follow-up:** How do you fix it? (`copy()`, `deepcopy()`, or immutable config via `frozenset`/env vars.)

### Intermediate

**Q:** When should you use `is` vs `==` for checking optional fields on a request payload?

**Expected answer:** Use `==` for values. Use `is` only for sentinel checks like `if field is None`. Never use `is` for strings or numbers (interning is an implementation detail).

**Production trade-off:** `is None` is fast and idiomatic; `== None` is ambiguous and can invoke `__eq__` on user-defined types.

### Advanced

**Q:** Two variables reference the same nested dict. You call `.copy()` on the outer dict and mutate an inner list. What breaks in a multi-tenant service?

**Expected answer:** Shallow copy shares nested objects. Tenant A's mutation can appear in Tenant B's data if they share nested structure. Need `deepcopy` or immutable data shapes.

---

## Production Notes

- **Shared mutable defaults** in service classes and module globals are a top source of cross-request data leaks — the mutable default argument bug scales to production.
- **Identity checks on strings** (`if token is "admin"`) are wrong; use value comparison.
- **ORM/session objects** often create reference graphs; understand what you're holding in memory per request.
- **`del` is not a guarantee** of immediate freeing; it drops a reference. In CPython, refcount may reclaim immediately; circular graphs wait for GC.
- Code review red flags: `== None`, `is` on non-sentinel values, `.copy()` assumed deep, module-level `cache = {}` without bounds.

---

## Future Relevance

| Later tool | How Part 3 shows up |
|------------|---------------------|
| **FastAPI** | Dependency-injected objects are references; request state must not alias globals |
| **Django** | Model instances are mutable objects; queryset evaluation creates new references |
| **PostgreSQL / SQLAlchemy** | Session identity map keeps objects alive by reference until `session.close()` |
| **Redis** | Cached JSON deserialized into new dicts each time — understand aliasing if you reuse objects |
| **Docker / workers** | Long-lived Gunicorn/Uvicorn workers amplify memory leaks from dangling references |
| **Distributed systems** | Serialization creates new objects; never assume identity across process boundaries |

---

## Professional Notes

- Code review: flag **`== None`**, **`is` for numbers/strings**, and **`.copy()` assumed deep**.  
- In long-running API workers, **`del` large per-request objects** when done to help memory (**Part 18**).  
- Never rely on **integer/string interning** for logic.  

---

## What's Next

**Part 4: Python Data Types** — int, float, str, bool, bytes, None in depth.

---

## Key Takeaways

| Concept | Key Takeaway |
|---|---|
| **Variables** | Names (labels) attached to objects, not boxes holding values |
| **Objects** | Have identity (id), type, and value; everything is an object |
| **References** | Variables are references (pointers) to objects |
| **Assignment** | Creates a new reference, never copies the object |
| **`is` vs `==`** | `is` = same object; `==` = same value; use `==` for comparisons |
| **Reference Counting** | Objects track their reference count; deallocated at zero |
| **Garbage Collection** | Generational GC handles circular references |
| **Integer Interning** | -5 to 256 are cached; don't rely on `is` for integers |
| **String Interning** | Identifier-like strings are cached; use `==` for comparison |

## Revision Checklist

- [ ] Can you draw a memory diagram showing names pointing to objects?
- [ ] Can you explain why `b = a` doesn't copy a list?
- [ ] Can you explain the difference between rebinding and mutating?
- [ ] Can you demonstrate the mutable default argument bug and fix?
- [ ] Can you explain reference counting with `sys.getrefcount()`?
- [ ] Can you explain why generational GC is needed beyond reference counting?
- [ ] Can you explain integer interning and its range?
- [ ] Can you correctly use `is` vs `==` in all scenarios?
- [ ] Can you trace through an assignment sequence and describe memory state at each step?
- [ ] Can you explain why `del x` doesn't necessarily delete the object?

---

*Previous: [Part 2 — How Python Works Internally](part_02_how_python_works.md) | Next: [Part 4 — Python Data Types](part_04_data_types.md)*
