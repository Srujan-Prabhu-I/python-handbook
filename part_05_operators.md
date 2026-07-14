# Part 5: Operators

> **After Part 4** you know the data. Here you learn **how operations dispatch** to dunder methods — and the subtle rules for `/`, `//`, `and`, and `in`.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Built-in types; truthiness | 4 |
| Variables, mutability, `+=` preview | 3 |

**Not in this chapter:** custom operator overloading in classes (**16**).

---

## Learning Objectives

1. Predict `/` vs `//` and negative floor division  
2. Explain what `and` / `or` return  
3. Use membership on sets vs lists by complexity  
4. Apply walrus operator where it clarifies code  

---

## 5.1 Arithmetic Operators

### Formal Definition

Arithmetic operators perform mathematical operations on numeric operands. Each operator corresponds to a **dunder method** on the object.

| Operator | Name | Example | Result | Dunder Method |
|---|---|---|---|---|
| `+` | Addition | `10 + 3` | `13` | `__add__` |
| `-` | Subtraction | `10 - 3` | `7` | `__sub__` |
| `*` | Multiplication | `10 * 3` | `30` | `__mul__` |
| `/` | True Division | `10 / 3` | `3.333...` | `__truediv__` |
| `//` | Floor Division | `10 // 3` | `3` | `__floordiv__` |
| `%` | Modulo | `10 % 3` | `1` | `__mod__` |
| `**` | Exponentiation | `2 ** 10` | `1024` | `__pow__` |

### ⚠️ Division Mental Model

> **❌ Wrong Mental Model**: "`/` always returns an integer like C."
>
> **✅ Correct Mental Model**: In Python 3, `/` ALWAYS returns a `float`. Use `//` for integer (floor) division.

```python
print(10 / 3)       # 3.3333333333333335 (float)
print(10 / 2)       # 5.0 (still float!)
print(10 // 3)      # 3 (int — floored)
print(-10 // 3)     # -4 (floors toward negative infinity, NOT toward zero!)
print(10 % 3)       # 1
print(-10 % 3)      # 2 (NOT -1! — consistent with floor division)
```

### Floor Division with Negative Numbers

| Expression | Result | Explanation |
|---|---|---|
| `7 // 2` | `3` | Floor of 3.5 = 3 |
| `-7 // 2` | `-4` | Floor of -3.5 = -4 (toward negative infinity) |
| `7 // -2` | `-4` | Floor of -3.5 = -4 |
| `-7 // -2` | `3` | Floor of 3.5 = 3 |

### Operator Overloading

```python
# + means different things for different types
3 + 4             # 7          (numeric addition)
"hello" + " world" # "hello world" (string concatenation)
[1, 2] + [3, 4]   # [1, 2, 3, 4] (list concatenation)

# * has overloaded behavior too
3 * 4             # 12         (numeric multiplication)
"ha" * 3          # "hahaha"   (string repetition)
[0] * 5           # [0, 0, 0, 0, 0] (list repetition)
```

---

## 5.2 Assignment Operators

| Operator | Example | Equivalent To |
|---|---|---|
| `=` | `x = 5` | Bind x to 5 |
| `+=` | `x += 3` | `x = x + 3` (or `x.__iadd__(3)` if mutable) |
| `-=` | `x -= 3` | `x = x - 3` |
| `*=` | `x *= 3` | `x = x * 3` |
| `/=` | `x /= 3` | `x = x / 3` |
| `//=` | `x //= 3` | `x = x // 3` |
| `%=` | `x %= 3` | `x = x % 3` |
| `**=` | `x **= 3` | `x = x ** 3` |
| `:=` | `y := f(x)` | Walrus operator (assign AND return value) |

### ⚠️ Augmented Assignment and Mutability

> **❌ Wrong Mental Model**: "`+=` always modifies the variable in-place."
>
> **✅ Correct Mental Model**: For **mutable** types (list, set, dict), `+=` calls `__iadd__` which modifies in-place. For **immutable** types (int, str, tuple), `+=` creates a new object and rebinds."

```python
# Immutable (int) — creates new object
x = 5
print(id(x))   # id_1
x += 3          # Creates new int(8), rebinds x
print(id(x))   # id_2 (DIFFERENT)

# Mutable (list) — modifies in place
lst = [1, 2]
print(id(lst))  # id_1
lst += [3, 4]   # Calls lst.__iadd__([3, 4]), modifies in place
print(id(lst))  # id_1 (SAME!)

# This matters for aliasing!
a = [1, 2]
b = a
a += [3]        # Mutates in place — b sees the change
print(b)        # [1, 2, 3]

a = (1, 2)
b = a
a += (3,)       # Creates new tuple — b still points to old one
print(b)        # (1, 2)
```

### Walrus Operator `:=` (Python 3.8+)

```python
# Without walrus — compute twice or use temp variable
data = get_data()
if data:
    process(data)

# With walrus — assign and test in one expression
if (data := get_data()):
    process(data)

# Useful in while loops
while (line := file.readline()) != '':
    process(line)

# Useful in comprehensions
results = [y for x in data if (y := expensive_transform(x)) > threshold]
```

---

## 5.3 Comparison Operators

| Operator | Meaning | Example | Dunder Method |
|---|---|---|---|
| `==` | Equal (by value) | `5 == 5` → `True` | `__eq__` |
| `!=` | Not equal | `5 != 3` → `True` | `__ne__` |
| `<` | Less than | `3 < 5` → `True` | `__lt__` |
| `>` | Greater than | `5 > 3` → `True` | `__gt__` |
| `<=` | Less or equal | `5 <= 5` → `True` | `__le__` |
| `>=` | Greater or equal | `5 >= 3` → `True` | `__ge__` |

### Chained Comparisons (Pythonic!)

```python
# Python supports mathematical chaining
x = 5
print(1 < x < 10)       # True (equivalent to: 1 < x and x < 10)
print(1 < x < 3)        # False

# This is elegant and readable
age = 25
if 18 <= age < 65:
    print("Working age")

# Works with any comparison
a, b, c = 1, 2, 3
print(a < b < c)         # True
print(a < b > c)         # False
```

### Comparing Different Types

```python
# Numeric types can be compared
print(1 == 1.0)          # True (int vs float)
print(1 == True)         # True (bool is subclass of int)
print(0 == False)        # True

# Strings compare lexicographically
print("apple" < "banana")  # True
print("abc" < "abd")       # True (compares char by char)

# Lists compare element by element
print([1, 2] < [1, 3])    # True
print([1, 2] < [1, 2, 0]) # True (shorter list is "less")

# Cannot compare incompatible types
# print(1 < "hello")      # TypeError in Python 3!
```

---

## 5.4 Logical Operators

| Operator | Meaning | Example |
|---|---|---|
| `and` | Logical AND | `True and False` → `False` |
| `or` | Logical OR | `True or False` → `True` |
| `not` | Logical NOT | `not True` → `False` |

### ⚠️ Critical Insight: Short-Circuit Evaluation

> **❌ Wrong Mental Model**: "`and` and `or` always return `True` or `False`."
>
> **✅ Correct Mental Model**: "`and` and `or` return **one of their operands**, not necessarily a boolean. They short-circuit: they stop evaluating as soon as the result is determined."

```python
# 'and' returns the FIRST falsy value, or the LAST value if all truthy
print(1 and 2 and 3)       # 3 (all truthy → returns last)
print(1 and 0 and 3)       # 0 (first falsy value)
print(1 and "" and 3)      # "" (first falsy value)

# 'or' returns the FIRST truthy value, or the LAST value if all falsy
print(0 or "" or "hello")  # "hello" (first truthy value)
print(0 or "" or [])       # [] (all falsy → returns last)
print(1 or 2 or 3)         # 1 (first truthy value)

# Practical use: default values
name = user_input or "Anonymous"    # Use "Anonymous" if input is falsy
config = custom_config or default_config
```

### Short-Circuit in Action

```python
# 'and' stops at first falsy → second operand NOT evaluated
result = False and expensive_function()   # expensive_function() NEVER called

# 'or' stops at first truthy → second operand NOT evaluated
result = True or expensive_function()     # expensive_function() NEVER called

# Practical: safe navigation
if data and data.get('key'):              # data.get() only called if data is truthy
    process(data['key'])
```

---

## 5.5 Membership Operators

| Operator | Meaning | Example |
|---|---|---|
| `in` | Tests membership | `"a" in "abc"` → `True` |
| `not in` | Tests non-membership | `4 not in [1,2,3]` → `True` |

### Performance Characteristics

| Container | `in` Complexity | Why |
|---|---|---|
| `list` | O(n) | Linear scan |
| `tuple` | O(n) | Linear scan |
| `str` | O(n) | Substring search |
| `set` | **O(1)** | Hash table lookup |
| `frozenset` | **O(1)** | Hash table lookup |
| `dict` | **O(1)** | Hash table lookup (checks keys) |

```python
# Use sets for frequent membership testing
# ❌ Slow (O(n) per check)
valid_countries = ["US", "UK", "IN", "DE", "FR"]
if country in valid_countries:  # Scans entire list
    process()

# ✅ Fast (O(1) per check)
valid_countries = {"US", "UK", "IN", "DE", "FR"}
if country in valid_countries:  # Hash lookup
    process()
```

### Data Engineering Relevance

```python
# Filtering records with set-based membership
valid_ids = set(load_valid_ids())  # Load once as set

for record in stream_records():
    if record['id'] in valid_ids:    # O(1) per check
        yield record

# String membership for parsing
line = "ERROR: Connection timeout at 2024-01-15"
if "ERROR" in line:
    log_error(line)
```

---

## 5.6 Identity Operators

| Operator | Meaning | Example |
|---|---|---|
| `is` | Same object (identity) | `x is None` |
| `is not` | Different objects | `x is not None` |

```python
# Correct usage
if result is None:
    handle_missing()

if result is not None:
    process(result)

# NEVER use for value comparison
# x is 42     ← WRONG (works by accident due to interning)
# x == 42     ← CORRECT
```

---

## 5.7 Bitwise Operators

| Operator | Name | Example | Result |
|---|---|---|---|
| `&` | AND | `5 & 3` | `1` (0101 & 0011 = 0001) |
| `\|` | OR | `5 \| 3` | `7` (0101 \| 0011 = 0111) |
| `^` | XOR | `5 ^ 3` | `6` (0101 ^ 0011 = 0110) |
| `~` | NOT | `~5` | `-6` (inverts all bits) |
| `<<` | Left shift | `5 << 1` | `10` (0101 → 1010) |
| `>>` | Right shift | `5 >> 1` | `2` (0101 → 0010) |

### Practical Applications

```python
# Permission flags (Unix-style)
READ    = 0b100    # 4
WRITE   = 0b010    # 2
EXECUTE = 0b001    # 1

# Combine permissions
user_perms = READ | WRITE          # 6 (0b110)

# Check permission
has_read = bool(user_perms & READ)  # True
has_exec = bool(user_perms & EXECUTE)  # False

# Remove permission
user_perms = user_perms & ~WRITE   # 4 (0b100 — write removed)

# Fast multiplication/division by powers of 2
x = 10
x << 1   # 20 (multiply by 2)
x << 3   # 80 (multiply by 8)
x >> 1   # 5  (divide by 2)
```

---

## 5.8 Operator Precedence

From **highest** to **lowest** precedence:

| Precedence | Operator | Description |
|---|---|---|
| 1 (highest) | `()` | Parentheses |
| 2 | `**` | Exponentiation |
| 3 | `+x`, `-x`, `~x` | Unary plus, minus, bitwise NOT |
| 4 | `*`, `/`, `//`, `%` | Multiplication, division, modulo |
| 5 | `+`, `-` | Addition, subtraction |
| 6 | `<<`, `>>` | Bitwise shifts |
| 7 | `&` | Bitwise AND |
| 8 | `^` | Bitwise XOR |
| 9 | `\|` | Bitwise OR |
| 10 | `==`, `!=`, `<`, `>`, `<=`, `>=`, `is`, `in` | Comparisons |
| 11 | `not` | Logical NOT |
| 12 | `and` | Logical AND |
| 13 (lowest) | `or` | Logical OR |

### Best Practice: Use Parentheses for Clarity

```python
# Ambiguous without knowing precedence
result = 2 + 3 * 4 ** 2    # What is this?

# Clear with parentheses
result = 2 + (3 * (4 ** 2))  # = 2 + (3 * 16) = 2 + 48 = 50
```

---

## 5.9 Evaluation Order

### Left-to-Right Evaluation

Python evaluates expressions **left to right** (except for exponentiation which is right-associative):

```python
# Left to right
result = f() + g() + h()    # f() called first, then g(), then h()

# Exponentiation is RIGHT-associative
2 ** 3 ** 2                  # = 2 ** (3 ** 2) = 2 ** 9 = 512
# NOT (2 ** 3) ** 2 = 8 ** 2 = 64
```

### Evaluation Order in Assignments

```python
# Right side fully evaluated before any assignment
a, b = b, a      # Swap works because (b, a) tuple is built first

# Multiple assignment
x = y = z = 0    # All bound to the same int(0) object
```

---

## Common Mistakes

### Mistake 1: Integer Division Confusion

```python
# Python 2: 10 / 3 = 3 (integer division)
# Python 3: 10 / 3 = 3.333... (true division)
# Use // for integer division in Python 3
```

### Mistake 2: Mutable Default + `+=`

```python
def bad(items=[]):
    items += [1]     # For lists, += mutates in-place!
    return items

print(bad())   # [1]
print(bad())   # [1, 1]  — Bug!
```

### Mistake 3: `or` for Defaults with Valid Falsy Values

```python
# Bug: 0 is a valid value but gets replaced
count = user_count or 10   # If user_count is 0, uses 10!

# Fix: Explicit None check
count = user_count if user_count is not None else 10
```

---

## Worked Example: Short-Circuit and `or` Defaults

### Code

```python
config = {}
name = config.get("name") or "Anonymous"
count = config.get("min") if config.get("min") is not None else 100

# Short-circuit — second part not evaluated
if config and config.get("nested") and config["nested"].get("key"):
    process(config["nested"]["key"])
```

### Execution Trace (`name = ... or "Anonymous"`)

```
config.get("name") → None (falsy)
`or` short-circuits — does not need right side for truthiness test
Returns "Anonymous" (right operand of or when left falsy)
```

### Execution Trace (`count` with `min=0`)

```
config.get("min") → 0
0 or 100 → 100  ← BUG if 0 is valid
Explicit None check preserves 0
```

---

## Key Takeaways

| Operator Category | Key Insight |
|---|---|
| **Arithmetic** | `/` always returns float; `//` floors toward negative infinity |
| **Assignment** | `+=` mutates mutable objects in-place; rebinds immutables |
| **Comparison** | Support chaining: `a < b < c` |
| **Logical** | Return operands, not booleans; short-circuit |
| **Membership** | Use `set` for O(1) membership testing |
| **Identity** | Use `is` only for `None`; use `==` for values |
| **Bitwise** | Useful for flags, permissions, binary data |

## Practice Problems

1. Evaluate `-7 // 2`, `-7 % 2`, and `7 % -2` — explain floor division rule.  
2. What does `(0 or "" or "hello")` return? What about `(1 or 2 or 3)`?  
3. Write permission check using `&` and `|` for READ/WRITE flags.  
4. Fix `threshold = cfg.get("min") or 100` when `0` is valid.  
5. Use walrus `:=` in `while (line := f.readline()):` pattern (preview **Part 14**).  

---

## Interview Questions

**Beginner:** `10 / 3` vs `10 // 3` in Python 3? — `/` → float; `//` → floored int.  

**Intermediate:** What do `and` / `or` return? — One of the operands; not always `bool`.  

**Advanced:** Why `x in big_set` faster than `x in big_list`? — Hash lookup O(1) vs linear scan O(n).  

---

## Professional Notes

- Use **sets** for membership filters on IDs loaded once (**Part 7**).  
- Never use **`or`** for numeric defaults when `0` is valid — use **`is not None`**.  
- Parentheses for mixed **`and`/`or`** — readability beats precedence memorization.  

---

## What's Next

**Part 6: Strings Deep Dive** — Unicode, UTF-8, f-strings, regex for ETL.

---

## Revision Checklist

- [ ] Can you explain why `10 / 3` returns a float in Python 3?
- [ ] Can you explain floor division behavior with negative numbers?
- [ ] Can you explain what `and`/`or` actually return?
- [ ] Can you write code using short-circuit evaluation for safe navigation?
- [ ] Can you explain `+=` behavior difference for lists vs integers?
- [ ] Can you use the walrus operator `:=` effectively?
- [ ] Can you explain why sets have O(1) membership testing?
- [ ] Can you list the operator precedence from highest to lowest?
- [ ] Can you explain right-associativity of `**`?
- [ ] Can you use bitwise operators for permission flags?

---

*Previous: [Part 4 — Python Data Types](part_04_data_types.md) | Next: [Part 6 — Strings Deep Dive](part_06_strings_deep_dive.md)*
