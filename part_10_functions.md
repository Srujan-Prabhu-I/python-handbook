# Part 10: Functions

> **After Part 9** you can loop over data. Here you **package** logic into reusable, testable units — the building blocks of every API handler, service layer, middleware, and background job.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Variables, rebinding, mutability | 3 |
| Control flow; `for` loops | 8–9 |
| Dict/list operations | 7 |

**Not in this chapter:** decorators on classes (**16**), async `def` (**19** intro only).

---

## Learning Objectives

1. Treat functions as **first-class objects**  
2. Master **parameters**: positional-only, keyword-only, `*args`, `**kwargs`  
3. Trace **LEGB** scope and fix `UnboundLocalError`  
4. Write **closures** and **decorators** with `functools.wraps`  
5. Extract NexusMart domain logic into pure service functions  

---

## 10.1 Function Fundamentals

### Formal Definition

A **function** is a named, reusable block of code that performs a specific task. In Python, functions are **first-class objects** — they can be assigned to variables, passed as arguments, returned from other functions, and stored in data structures.

```python
def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}!"

# Functions are objects
print(type(greet))          # <class 'function'>
print(greet.__name__)       # "greet"
print(greet.__doc__)        # "Return a greeting message."

# Can be assigned to variables
say_hello = greet
say_hello("Alice")          # "Hello, Alice!"
```

### Function Definition is Runtime

```python
# 'def' is an EXECUTABLE statement — it creates a function object at runtime
print("Before def")

def my_func():
    return 42

print("After def")
print(type(my_func))        # <class 'function'>
# The function object was created when Python executed the 'def' line
```

---

## 10.2 Parameters and Arguments

### Parameter Types

```python
def example(
    pos_only,           # Positional-only (before /)
    /,                  # Separator: everything before is positional-only
    normal,             # Normal parameter (positional or keyword)
    *,                  # Separator: everything after is keyword-only
    kw_only,            # Keyword-only parameter
):
    pass

# Python 3.8+ syntax (PEP 570)
def divmod_custom(x, y, /):      # x, y are positional-only
    return x // y, x % y

divmod_custom(10, 3)              # ✅ OK
# divmod_custom(x=10, y=3)       # ❌ TypeError — positional-only!
```

### Arguments vs Parameters

| Term | Definition | Example |
|---|---|---|
| **Parameter** | Variable name in function definition | `def f(x, y):` — x, y are parameters |
| **Argument** | Value passed to function when called | `f(3, 4)` — 3, 4 are arguments |
| **Positional argument** | Matched by position | `f(3, 4)` |
| **Keyword argument** | Matched by name | `f(x=3, y=4)` |

### Default Parameters

```python
def connect(host="localhost", port=5432, database="main"):
    return f"Connecting to {host}:{port}/{database}"

connect()                                    # All defaults
connect("db-server")                         # Override host only
connect(port=3306, database="analytics")     # Override specific params
```

### ⚠️ Mutable Default Argument Bug

> **❌ Wrong Mental Model**: "Default values are created each time the function is called."
>
> **✅ Correct Mental Model**: "Default values are created **once** when the function is **defined** (when `def` executes). If the default is mutable, the same object is shared across all calls."

```python
# ❌ BUG — mutable default
def append_to(item, target=[]):
    target.append(item)
    return target

print(append_to(1))     # [1]
print(append_to(2))     # [1, 2]  ← BUG! Same list reused!
print(append_to(3))     # [1, 2, 3]

# Where is this default stored?
print(append_to.__defaults__)   # ([1, 2, 3],) — the shared list!

# ✅ FIX — use None sentinel
def append_to(item, target=None):
    if target is None:
        target = []    # New list created each call
    target.append(item)
    return target

print(append_to(1))     # [1]
print(append_to(2))     # [2] ✅ Correct!
```

---

## 10.3 Return Values

```python
# Single return value
def square(x):
    return x ** 2

# Multiple return values (actually returns a tuple)
def divide(a, b):
    return a // b, a % b

quotient, remainder = divide(17, 5)    # Tuple unpacking

# No return = returns None
def greet(name):
    print(f"Hello, {name}")
    # Implicit: return None

result = greet("Alice")
print(result)                           # None
```

---

## 10.4 Scope and the LEGB Rule

### Formal Definition

**Scope** determines the visibility and lifetime of a name. Python resolves names using the **LEGB** rule — it searches four scopes in order.

![LEGB Scope Rule](diagrams/legb_scope_rule.png)

### LEGB Lookup Order

| Scope | Description | Lifetime |
|---|---|---|
| **L — Local** | Inside the current function | Duration of function call |
| **E — Enclosing** | In enclosing function(s) | Duration of enclosing function |
| **G — Global** | At the module level | Duration of program |
| **B — Built-in** | Python built-ins | Always available |

```python
x = "global"                    # G — Global scope

def outer():
    x = "enclosing"             # E — Enclosing scope
    
    def inner():
        x = "local"             # L — Local scope
        print(x)                # "local" — L found first
    
    inner()
    print(x)                    # "enclosing" — E scope

outer()
print(x)                        # "global" — G scope
print(len)                      # <built-in function len> — B scope
```

### ⚠️ The Scope Trap: `UnboundLocalError`

> **❌ Wrong Mental Model**: "I can read and write to a global variable inside a function."
>
> **✅ Correct Mental Model**: "If you **assign** to a variable anywhere inside a function, Python treats it as **local** for the ENTIRE function — even BEFORE the assignment line."

```python
x = 10

def broken():
    print(x)       # UnboundLocalError! Python sees x = ... below and treats x as local
    x = 20         # This assignment makes x local for the ENTIRE function

# ✅ FIX 1: Use 'global' keyword
def fixed_global():
    global x
    print(x)       # 10
    x = 20         # Modifies the global x

# ✅ FIX 2: Don't shadow — use different name
def fixed_rename():
    print(x)       # 10 — reads global
    local_x = 20   # Different name, no confusion

# Enclosing scope version
def outer():
    count = 0
    
    def inner():
        nonlocal count    # Required to modify enclosing variable
        count += 1
    
    inner()
    print(count)          # 1
```

---

## 10.5 `*args` and `**kwargs`

### Formal Definition

- `*args` collects extra **positional** arguments into a **tuple**
- `**kwargs` collects extra **keyword** arguments into a **dict**

```python
def flexible(*args, **kwargs):
    print(f"Positional: {args}")      # tuple
    print(f"Keyword: {kwargs}")       # dict

flexible(1, 2, 3, name="Alice", age=30)
# Positional: (1, 2, 3)
# Keyword: {'name': 'Alice', 'age': 30}
```

### Unpacking Arguments

```python
def add(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
add(*numbers)                # Unpacks list as positional args: add(1, 2, 3)

config = {"a": 1, "b": 2, "c": 3}
add(**config)                # Unpacks dict as keyword args: add(a=1, b=2, c=3)
```

### Data Engineering Connections: Flexible Configuration

```python
def create_db_pool(host, port, **options):
    """Build a connection pool with optional overrides from env/config."""
    pool = DatabasePool(host, port)
    if options.get("ssl"):
        pool.enable_ssl()
    if options.get("timeout"):
        pool.set_timeout(options["timeout"])
    if options.get("max_connections"):
        pool.set_max_connections(options["max_connections"])
    return pool

# FastAPI dependency or app startup: merge defaults + overrides
conn = create_db_pool("db-host", 5432, ssl=True, timeout=30, max_connections=20)
```

`**kwargs` is how data engineering code accepts optional config without exploding parameter lists — same pattern as database drivers, HTTP clients, and cache clients.

---

## 10.6 Lambda Functions

### Formal Definition

A **lambda** is an anonymous function defined with a single expression. It can take any number of arguments but can only contain **one expression** (no statements).

```python
# Lambda syntax
square = lambda x: x ** 2
add = lambda x, y: x + y

# Equivalent to:
def square(x):
    return x ** 2

# Lambdas are commonly used with higher-order functions
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
sorted(numbers, key=lambda x: -x)           # Sort descending
sorted(names, key=lambda name: name.lower()) # Case-insensitive sort

# With filter and map
evens = list(filter(lambda x: x % 2 == 0, numbers))
squares = list(map(lambda x: x**2, numbers))
```

### When to Use Lambda vs Named Function

| Use Lambda | Use Named Function |
|---|---|
| Simple, single-expression logic | Multi-line logic |
| Short-lived (as argument to another function) | Reusable across code |
| Sort keys, filter predicates | Complex transformations |
| When giving it a name adds no clarity | When a descriptive name helps readability |

---

## 10.7 Recursion

### Formal Definition

**Recursion** is when a function calls itself. Every recursive function needs a **base case** (termination condition) and a **recursive case**.

```python
def factorial(n):
    if n <= 1:           # Base case
        return 1
    return n * factorial(n - 1)   # Recursive case

print(factorial(5))      # 120

# Recursion limit
import sys
print(sys.getrecursionlimit())   # 1000 (default)
# sys.setrecursionlimit(5000)    # Can increase (use carefully)
```

### Recursion for Data Structures

```python
# Flatten nested structures (common in JSON data)
def flatten(data, prefix=''):
    """Flatten a nested dict into a single-level dict with dot-notation keys."""
    result = {}
    for key, value in data.items():
        full_key = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            result.update(flatten(value, full_key))    # Recurse
        elif isinstance(value, list):
            for i, item in enumerate(value):
                if isinstance(item, dict):
                    result.update(flatten(item, f"{full_key}[{i}]"))
                else:
                    result[f"{full_key}[{i}]"] = item
        else:
            result[full_key] = value
    return result

# Usage
nested = {"user": {"name": "Alice", "address": {"city": "NYC", "zip": "10001"}}}
print(flatten(nested))
# {'user.name': 'Alice', 'user.address.city': 'NYC', 'user.address.zip': '10001'}
```

### Recursion vs Iteration

| Aspect | Recursion | Iteration |
|---|---|---|
| Stack usage | Uses call stack frames | No extra stack |
| Memory | O(n) stack space | O(1) typically |
| Readability | Cleaner for tree/graph problems | Cleaner for linear problems |
| Speed | Slower (function call overhead) | Faster |
| Risk | Stack overflow for deep recursion | No stack risk |

---

## 10.8 Closures

### Formal Definition

A **closure** is a function that **remembers** the values from its enclosing scope, even after the enclosing function has returned.

```python
def make_multiplier(factor):
    def multiply(x):
        return x * factor     # 'factor' is from enclosing scope — captured!
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))      # 10
print(triple(5))      # 15

# The inner function "remembers" factor even after make_multiplier returned
print(double.__closure__)              # (<cell object>,)
print(double.__closure__[0].cell_contents)  # 2
```

### How Closures Work Internally

When a closure is created:
1. Python detects that the inner function references a variable from the enclosing scope
2. The variable is stored in a **cell object** (not on the stack)
3. The cell object survives the enclosing function's return
4. The inner function's `__closure__` attribute references these cells

### ⚠️ The Late Binding Closure Trap

> **❌ Wrong Mental Model**: "Each closure captures the value of the variable at the time of creation."
>
> **✅ Correct Mental Model**: "Closures capture the **variable** (name), not the **value**. The value is looked up at **call time**, not at creation time."

```python
# ❌ BUG — all closures see i = 4 (the final value)
funcs = []
for i in range(5):
    funcs.append(lambda: i)

print([f() for f in funcs])     # [4, 4, 4, 4, 4] ← All return 4!

# ✅ FIX — capture the value with a default argument
funcs = []
for i in range(5):
    funcs.append(lambda i=i: i)   # i=i captures current value

print([f() for f in funcs])     # [0, 1, 2, 3, 4] ✅
```

### Data Engineering Connections: Closures for Configuration

```python
def make_status_resolver(mapping, default="unknown"):
    """Factory: returns a closure that maps API codes to display labels."""
    def resolve(code):
        return mapping.get(code, default)
    return resolve

# Specialized resolvers bound at app startup
order_status = make_status_resolver({"completed": "Completed", "pending": "Pending", "cancelled": "Cancelled"})
http_status = make_status_resolver({404: "Not Found", 500: "Internal Error"})

# Use in response serializer
labels = [order_status(o["status"]) for o in orders]
```

Closures let you **configure behavior once** and reuse it across handlers — the same idea behind partial application in middleware and dependency injection.

---

## 10.9 Decorators

### Formal Definition

A **decorator** is a function that takes a function as input and returns a modified (enhanced) function. The `@decorator` syntax is syntactic sugar for function wrapping.

![Decorator Flow](diagrams/decorator_flow.png)

### Basic Decorator Pattern

```python
import functools
import time

def timer(func):
    """Measure execution time of a function."""
    @functools.wraps(func)    # Preserves original function's metadata
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timer
def process_data(records):
    """Process a list of records."""
    return [transform(r) for r in records]

# process_data = timer(process_data)  ← This is what @ does
```

### Why `functools.wraps` Matters

```python
# Without @functools.wraps
def bad_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@bad_decorator
def my_func():
    """My docstring."""
    pass

print(my_func.__name__)     # "wrapper" ← Wrong!
print(my_func.__doc__)      # None       ← Lost!

# With @functools.wraps
def good_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@good_decorator
def my_func():
    """My docstring."""
    pass

print(my_func.__name__)     # "my_func" ✅
print(my_func.__doc__)      # "My docstring." ✅
```

### Decorators with Arguments

```python
def retry(max_attempts=3, delay=1):
    """Decorator that retries a function on failure."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts:
                        raise
                    print(f"Attempt {attempt} failed: {e}. Retrying in {delay}s...")
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(max_attempts=5, delay=2)
def fetch_data(url):
    """Fetch data from API."""
    response = requests.get(url)
    response.raise_for_status()
    return response.json()
```

### Stacking Decorators

```python
@timer
@retry(max_attempts=3)
@validate_input
def handle_order_batch(data):
    ...

# Equivalent to:
# handle_order_batch = timer(retry(max_attempts=3)(validate_input(handle_order_batch)))
# Applied bottom to top, executed top to bottom
```

### Data Engineering Connections: Practical Decorators

```python
import logging
import functools

# Request logging decorator (middleware-style)
def log_execution(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"Starting {func.__name__}")
        try:
            result = func(*args, **kwargs)
            logging.info(f"Completed {func.__name__} successfully")
            return result
        except Exception as e:
            logging.error(f"Failed {func.__name__}: {e}")
            raise
    return wrapper

# Payload validation decorator (before handler runs)
def require_fields(required_keys):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(payload: dict, *args, **kwargs):
            missing = set(required_keys) - set(payload.keys())
            if missing:
                raise ValueError(f"Missing fields: {missing}")
            return func(payload, *args, **kwargs)
        return wrapper
    return decorator

@log_execution
@require_fields(["id", "name", "amount"])
def create_order(payload):
    """Persist order from validated JSON body."""
    ...
```

**Data Engineering decorator roles:** authentication (`@require_auth`), authorization (`@require_role("admin")`), rate limiting (`@rate_limit(100)`), request timing, idempotency checks. FastAPI uses **dependency injection** for the same cross-cutting concerns — decorators teach the underlying wrap pattern.

---

## Interview Questions

| Question | Key Points |
|---|---|
| What are first-class functions? | Functions are objects — assignable, passable, storable |
| Explain the mutable default argument bug | Defaults created once at def time; use None sentinel |
| What is LEGB? | Local → Enclosing → Global → Built-in scope resolution |
| What causes `UnboundLocalError`? | Assigning to a variable anywhere in function makes it local everywhere |
| What is a closure? | Function that captures variables from enclosing scope |
| What is the late binding closure trap? | Closures capture variables, not values; all see final value |
| How do decorators work? | Wrapping: `@dec` means `func = dec(func)` |
| Why use `functools.wraps`? | Preserves original function's `__name__`, `__doc__`, etc. |

---

## Summary

| Concept | Key Takeaway |
|---|---|
| **Functions** | First-class objects; `def` is executable at runtime |
| **Parameters** | Positional-only, keyword-only, `*args`, `**kwargs` |
| **Scope** | LEGB rule; `global`/`nonlocal` for write access to outer scopes |
| **Closures** | Capture enclosing variables (not values) — beware late binding |
| **Decorators** | Function wrapping with `@` syntax; always use `functools.wraps` |
| **Lambda** | Anonymous single-expression functions; use sparingly |
| **Mutable defaults** | Created once; use `None` sentinel pattern |

## Worked Example: Pure Cleaning Functions (NexusMart)

```python
def line_total(order: dict) -> float:
    return order["qty"] * order["unit_price"]

def is_completed(order: dict) -> bool:
    return order.get("status") == "completed"

def revenue_completed(orders: list) -> float:
    total = 0.0
    for order in orders:
        if is_completed(order):
            total += line_total(order)
    return total
```

**Why pure helpers matter:** each function has one job; unit tests pass sample dicts without a database.

---

## Practice Problems

1. Write `normalize_email(record)` returning lowercased email or `None`.  
2. Fix mutable default `def f(items=[]):` using `None` sentinel.  
3. Write a decorator `@log_duration` printing elapsed seconds.  
4. Explain late-binding closure bug with `lambda i=i` in a loop.  
5. Use `*args` / `**kwargs` for a flexible `merge_configs(default, **overrides)`.  

---

## Data Engineering Connections

Functions are how data engineering code stays maintainable:

- **Handlers** should be thin — delegate to **service functions** that are pure and testable.
- **Closures** configure serializers, auth checks, and connection factories at startup.
- **Decorators** implement cross-cutting concerns: logging, auth, rate limits, retries (same idea as FastAPI dependencies and Django middleware).
- **LEGB / mutable defaults** cause production bugs when module-level state leaks across requests in long-lived workers.
- **`*args` / `**kwargs`** power flexible config merging (12-factor apps: defaults + env overrides).

---

## Data Engineering Interview Perspective

### Beginner

**Q:** What is the mutable default argument bug? Why is it dangerous in a web server?

**Expected answer:** Default `[]` is created once at function definition time. All calls share the same list — request A's data can appear in request B. Fix with `None` sentinel.

### Intermediate

**Q:** Explain how `@decorator` works and why `functools.wraps` matters.

**Expected answer:** `@dec` is `func = dec(func)`. The decorator returns a wrapper. Without `wraps`, `__name__` and `__doc__` are lost — breaks logging, OpenAPI schema generation, and stack traces.

**Follow-up:** How does decorator stacking order affect execution?

### Advanced

**Q:** What is the late-binding closure trap? Give a data engineering example.

**Expected answer:** Closures capture variable names, not values at creation time. Loop-created lambdas that all reference `i` see the final `i`. Fix with default arg `lambda i=i: ...` or functools.partial.

---

## Production Notes

- **Pure service functions** (no global mutation) simplify unit testing without spinning up HTTP or DB.
- Always **`@functools.wraps`** on decorators — observability tools rely on correct `__name__`.
- Avoid **`global`** for request-scoped or per-tenant config; pass explicitly or use dependency injection.
- **Mutable defaults** in shared helpers are a top source of cross-request contamination in Gunicorn/Uvicorn workers.
- Decorator order matters: auth before business logic; logging outermost to capture full duration.

---

## Future Relevance

| Tool | Functions connection |
|------|---------------------|
| **FastAPI** | `Depends()` is dependency injection; decorators teach the wrap/replace pattern |
| **Django** | Views as functions; middleware stack ≈ decorator chain |
| **Celery** | Tasks are functions; retry decorators mirror `@retry` patterns |
| **Redis rate limiting** | Closure factories bind limit/window at startup |
| **Testing** | `pytest` fixtures are closure-like — setup captured, teardown after test |

---

## Professional Notes

- **Pure functions** (no global mutation) simplify testing services and serializers.  
- Always **`@functools.wraps`** on decorators.  
- Avoid **`global`**; pass config dicts explicitly.  

---

## What's Next

**Part 11: Comprehensions** — concise transforms for API payloads and query results.

---

## Revision Checklist

- [ ] Can you explain why functions are "first-class objects"?
- [ ] Can you explain and fix the mutable default argument bug?
- [ ] Can you trace name resolution through LEGB scopes?
- [ ] Can you explain `UnboundLocalError` and how to fix it?
- [ ] Can you write a closure and explain what `__closure__` contains?
- [ ] Can you explain the late binding closure trap and fix it?
- [ ] Can you write a decorator with arguments?
- [ ] Can you explain why `functools.wraps` is important?
- [ ] Can you use `*args` and `**kwargs` for flexible functions?
- [ ] Can you explain the difference between `global` and `nonlocal`?

---

*Previous: [Part 9 — Loops and Iteration](part_09_loops_iteration.md) | Next: [Part 11 — Comprehensions](part_11_comprehensions.md)*
