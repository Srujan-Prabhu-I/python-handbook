# Part 4: Python Data Types

> **After Part 3** you understand objects. Here you study **built-in types** — their behavior, memory, and the mutability rules that explain most Python bugs.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Names vs objects; immutability intro | 3 |
| `is` vs `==`; assignment as binding | 3 |

**Not in this chapter:** collections (**7**), string formatting/regex depth (**6** overlaps — read both).

---

## Learning Objectives

1. Master `int`, `float`, `bool`, `str`, `bytes`, `None`  
2. Explain float imprecision and use `Decimal` for money  
3. List all falsy values  
4. Encode/decode UTF-8 correctly  

---

## Overview

Python's type system is built on a fundamental principle: **everything is an object**, and every object has a type. This part covers every built-in data type in depth.

### Type Hierarchy

| Category | Types | Mutable? |
|---|---|---|
| **Numeric** | `int`, `float`, `complex`, `bool` | ❌ Immutable |
| **Text** | `str` | ❌ Immutable |
| **Binary** | `bytes`, `bytearray` | `bytes` ❌ / `bytearray` ✅ |
| **Sequence** | `list`, `tuple`, `range` | `list` ✅ / `tuple`, `range` ❌ |
| **Set** | `set`, `frozenset` | `set` ✅ / `frozenset` ❌ |
| **Mapping** | `dict` | ✅ Mutable |
| **Special** | `NoneType` | ❌ Immutable |

### ⚠️ Mutable vs Immutable — The Core Distinction

> **❌ Wrong Mental Model**: "Immutable means you can't change the variable."
>
> **✅ Correct Mental Model**: "Immutable means the **object itself** cannot be modified after creation. The variable (name) can be rebound to a different object."
>
> **Why Beginners Get Confused**: `x = 5; x = 10` looks like you're "changing" x. But you're actually creating a new `int(10)` object and rebinding the name `x` to it. The original `int(5)` object was never modified.

```python
# Immutable — rebinding, not mutating
x = "hello"
print(id(x))    # id_1
x = x + " world"
print(id(x))    # id_2 (DIFFERENT object!)

# Mutable — actually mutating the same object
lst = [1, 2, 3]
print(id(lst))  # id_1
lst.append(4)
print(id(lst))  # id_1 (SAME object, modified in place)
```

---

## 4.1 Numeric Types

### 4.1.1 `int` — Integers

#### Formal Definition

Python's `int` type represents integers of **arbitrary precision** — there is no maximum value (limited only by available memory).

#### Internal Representation

| Aspect | Detail |
|---|---|
| **Precision** | Unlimited (unlike C's 32/64-bit) |
| **Implementation** | Array of 30-bit "digits" (C unsigned ints) |
| **Small int cache** | -5 to 256 are pre-allocated (interning) |
| **Memory** | 28 bytes for small ints; grows with magnitude |
| **Base object** | `PyLongObject` in CPython |

```python
import sys

# Memory usage grows with magnitude
print(sys.getsizeof(0))           # 28 bytes
print(sys.getsizeof(1))           # 28 bytes
print(sys.getsizeof(256))         # 28 bytes
print(sys.getsizeof(2**30))       # 32 bytes (needs more digits)
print(sys.getsizeof(2**100))      # 44 bytes
print(sys.getsizeof(2**1000))     # 164 bytes
```

#### Integer Literals

```python
decimal = 42              # Base 10
binary = 0b101010         # Base 2  → 42
octal = 0o52              # Base 8  → 42
hexadecimal = 0x2A        # Base 16 → 42

# Readability underscores (PEP 515, Python 3.6+)
population = 7_900_000_000    # Same as 7900000000
budget = 1_000_000            # Same as 1000000
binary = 0b1111_0000          # Same as 0b11110000
```

#### Key Operations

```python
# Arithmetic
10 + 3      # 13 (addition)
10 - 3      # 7  (subtraction)
10 * 3      # 30 (multiplication)
10 / 3      # 3.3333... (true division → returns float!)
10 // 3     # 3  (floor division → returns int)
10 % 3      # 1  (modulo)
10 ** 3     # 1000 (exponentiation)

# Built-in functions
abs(-42)         # 42
pow(2, 10)       # 1024
pow(2, 10, 1000) # 24 (modular exponentiation: 2^10 % 1000)
divmod(10, 3)    # (3, 1) → (quotient, remainder)
```

#### Data Engineering Relevance

```python
# Integer IDs in databases
user_id = 1_000_000_001

# Row counts in pipelines
total_rows = 150_000_000

# Epoch timestamps
import time
timestamp = int(time.time())  # 1700000000

# Bit flags for configuration
READ  = 0b001
WRITE = 0b010
EXEC  = 0b100
permissions = READ | WRITE    # 0b011
```

---

### 4.1.2 `float` — Floating Point Numbers

#### Formal Definition

Python's `float` type represents **double-precision floating-point numbers** as defined by IEEE 754, using 64 bits (8 bytes) of storage.

#### Internal Representation

| Component | Bits | Purpose |
|---|---|---|
| Sign | 1 | Positive (0) or negative (1) |
| Exponent | 11 | Scale factor (powers of 2) |
| Mantissa | 52 | Significant digits |
| **Total** | **64** | ~15-17 significant decimal digits |

#### ⚠️ Critical Mental Model: Floating Point Imprecision

> **❌ Wrong Mental Model**: "0.1 + 0.2 should equal 0.3"
>
> **✅ Correct Mental Model**: "Most decimal fractions cannot be represented exactly in binary. 0.1 in binary is a repeating fraction (like 1/3 in decimal). Floating point arithmetic is **approximate**."

```python
# The classic floating point surprise
print(0.1 + 0.2)              # 0.30000000000000004
print(0.1 + 0.2 == 0.3)       # False!

# Safe comparison
import math
print(math.isclose(0.1 + 0.2, 0.3))  # True

# For exact decimal arithmetic
from decimal import Decimal
print(Decimal('0.1') + Decimal('0.2'))  # 0.3 (exact!)
print(Decimal('0.1') + Decimal('0.2') == Decimal('0.3'))  # True
```

#### Special Float Values

```python
pos_inf = float('inf')        # Positive infinity
neg_inf = float('-inf')       # Negative infinity
not_a_number = float('nan')   # Not a Number

# NaN is never equal to anything, including itself!
print(float('nan') == float('nan'))   # False
print(math.isnan(float('nan')))       # True (use this instead)
```

#### Data Engineering Relevance

```python
# ALWAYS use Decimal for financial data
from decimal import Decimal

# ❌ WRONG — floating point errors in financial calculations
price = 19.99
tax = price * 0.07            # 1.3993000000000002 (imprecise!)

# ✅ CORRECT — Decimal for money
price = Decimal('19.99')
tax = price * Decimal('0.07')  # 1.3993 (exact)

# Handling NaN in data pipelines
import math
def clean_value(val):
    if val is None or (isinstance(val, float) and math.isnan(val)):
        return 0.0
    return float(val)
```

---

### 4.1.3 `complex` — Complex Numbers

#### Formal Definition

Python's `complex` type represents complex numbers with a real and imaginary part, both stored as `float` values.

```python
z = 3 + 4j           # Complex literal (j is the imaginary unit)
z = complex(3, 4)     # Constructor form

print(z.real)         # 3.0
print(z.imag)         # 4.0
print(abs(z))         # 5.0 (magnitude: √(3² + 4²))
print(z.conjugate())  # (3-4j)
```

#### Practical Use Cases

- Signal processing (FFT)
- Electrical engineering (impedance calculations)
- Scientific computing
- Rarely used directly in Data Engineering

---

### 4.1.4 `bool` — Booleans

#### Formal Definition

`bool` is a **subclass of `int`**. `True` is `1` and `False` is `0`. This is not a metaphor — it's an actual inheritance relationship.

```python
print(isinstance(True, int))    # True
print(True + True)              # 2
print(True * 10)                # 10
print(False + 0)                # 0

# bool inherits from int
print(bool.__bases__)           # (<class 'int'>,)
print(issubclass(bool, int))    # True
```

#### Truthiness and Falsiness

Every Python object can be evaluated as a boolean:

| Falsy Values | Truthy Values |
|---|---|
| `False` | `True` |
| `0`, `0.0`, `0j` | Any non-zero number |
| `""` (empty string) | Any non-empty string |
| `[]` (empty list) | Any non-empty list |
| `()` (empty tuple) | Any non-empty tuple |
| `{}` (empty dict) | Any non-empty dict |
| `set()` (empty set) | Any non-empty set |
| `None` | Almost everything else |
| Objects with `__bool__` returning `False` | Objects with `__bool__` returning `True` |
| Objects with `__len__` returning `0` | Objects with `__len__` returning non-zero |

```python
# Pythonic boolean checks
if my_list:         # Instead of: if len(my_list) > 0:
    process(my_list)

if not result:      # Instead of: if result == None or result == [] or ...
    handle_empty()

# Counting with booleans
data = [1, -3, 5, -2, 8, -1]
positive_count = sum(x > 0 for x in data)    # 3 (True=1, False=0)
```

---

## 4.2 Text Type — `str`

#### Formal Definition

Python's `str` type represents an **immutable sequence of Unicode code points**. Strings in Python 3 are always Unicode.

#### Internal Representation (CPython)

CPython uses a **flexible string representation** (PEP 393) that chooses the most compact encoding:

| Character Range | Encoding | Bytes per Character |
|---|---|---|
| ASCII only (U+0000 to U+007F) | Latin-1 | 1 byte |
| BMP (U+0000 to U+FFFF) | UCS-2 | 2 bytes |
| Full Unicode (U+0000 to U+10FFFF) | UCS-4 | 4 bytes |

```python
import sys

# Memory depends on character content
ascii_str = "hello"               # 1 byte/char
print(sys.getsizeof(ascii_str))   # 54 bytes (49 overhead + 5 chars)

emoji_str = "hello 🌍"            # 4 bytes/char (entire string!)
print(sys.getsizeof(emoji_str))   # 80 bytes
```

#### Key String Properties

```python
# Immutability
s = "hello"
# s[0] = 'H'    # TypeError! Strings are immutable.
s = 'H' + s[1:]  # Create a NEW string: "Hello"

# String interning
a = "hello"
b = "hello"
print(a is b)     # True (interned — identifier-like)

# Length and indexing
s = "Python"
len(s)            # 6
s[0]              # 'P' (first)
s[-1]             # 'n' (last)
s[1:4]            # 'yth' (slicing)
s[::-1]           # 'nohtyP' (reverse)
```

#### String Methods (Most Important)

```python
s = "  Hello, World!  "

# Cleaning
s.strip()          # "Hello, World!"
s.lstrip()         # "Hello, World!  "
s.rstrip()         # "  Hello, World!"

# Case
s.strip().upper()  # "HELLO, WORLD!"
s.strip().lower()  # "hello, world!"
s.strip().title()  # "Hello, World!"

# Searching
s.find("World")    # 9 (index) or -1 if not found
s.index("World")   # 9 (raises ValueError if not found)
s.count("l")       # 3

# Testing
"hello".isalpha()    # True
"12345".isdigit()    # True
"hello123".isalnum() # True

# Splitting and joining
"a,b,c".split(",")          # ['a', 'b', 'c']
",".join(['a', 'b', 'c'])   # "a,b,c"
"hello world".split()        # ['hello', 'world'] (whitespace split)

# Replacing
"hello world".replace("world", "Python")  # "hello Python"

# Checking prefixes/suffixes
"data_2024.csv".startswith("data_")  # True
"data_2024.csv".endswith(".csv")     # True
```

---

## 4.3 Binary Types

### 4.3.1 `bytes` — Immutable Byte Sequences

```python
# Creating bytes
b1 = b"hello"               # Bytes literal (ASCII only)
b2 = bytes([72, 101, 108])  # From list of integers (0-255)
b3 = "hello".encode('utf-8') # Encoding a string

print(b3)          # b'hello'
print(b3[0])       # 72 (integer value of 'H')
print(type(b3))    # <class 'bytes'>

# Decoding bytes to string
text = b3.decode('utf-8')    # "hello"
```

### 4.3.2 `bytearray` — Mutable Byte Sequences

```python
ba = bytearray(b"hello")
ba[0] = 72          # Modify in place (unlike bytes)
ba.append(33)       # Add byte
print(ba)           # bytearray(b'Hello!')
```

### Data Engineering Relevance

```python
# Reading binary data from files
with open('data.parquet', 'rb') as f:
    header = f.read(4)
    if header == b'PAR1':
        print("Valid Parquet file")

# Network data (API responses)
import json
response_bytes = b'{"name": "Alice", "age": 30}'
data = json.loads(response_bytes.decode('utf-8'))

# Encoding for storage/transmission
data_str = json.dumps({"key": "value"})
data_bytes = data_str.encode('utf-8')  # For sending over network
```

---

## 4.4 Special Type — `NoneType`

### Formal Definition

`None` is Python's **null value** — a singleton object of type `NoneType`. There is exactly **one** `None` object in every Python process.

```python
x = None
print(type(x))        # <class 'NoneType'>
print(x is None)      # True (ALWAYS use 'is' for None checks)
print(id(None))       # Same across all references
```

### Semantics of None

| Usage | Example |
|---|---|
| **No return value** | Functions without explicit `return` return `None` |
| **Missing/undefined** | Default parameter values, absent data |
| **Sentinel value** | "Nothing was provided" |
| **Initialization** | `result = None` before computation |

### ⚠️ None is NOT:

```python
# None is NOT zero
None == 0       # False
# None is NOT empty string
None == ""      # False
# None is NOT False
None == False   # False
# None is NOT an empty list
None == []      # False

# None IS falsy
bool(None)      # False
if None:
    print("won't execute")
```

### Why Use `is None` Instead of `== None`

```python
# A class can override __eq__ to make == return True for None
class Sneaky:
    def __eq__(self, other):
        return True

s = Sneaky()
print(s == None)    # True (misleading!)
print(s is None)    # False (correct!)
```

### Data Engineering Relevance

```python
# None in data processing = missing values
def process_record(record):
    name = record.get('name')    # Returns None if key missing
    if name is None:
        name = "UNKNOWN"
    return name.upper()

# None vs NaN in data pipelines
# None = Python's null (general purpose)
# float('nan') = IEEE 754 NaN (numeric context)
# pandas.NaT = Not a Time (datetime context)
```

---

## Performance Comparison

| Type | Memory (typical) | Create Time | Notes |
|---|---|---|---|
| `int` (small) | 28 bytes | Very fast (cached) | Interned -5 to 256 |
| `int` (large) | 28+ bytes | Fast | Grows with magnitude |
| `float` | 24 bytes | Fast | Fixed IEEE 754 |
| `bool` | 28 bytes | Very fast (cached) | Only True and False exist |
| `str` (short) | ~50 bytes | Fast | May be interned |
| `bytes` | ~33+ bytes | Fast | Immutable |
| `None` | 16 bytes | N/A (singleton) | Only one exists |

---

## Worked Example: Money Must Not Use `float`

### Input

Line item: price `$19.99`, tax rate `7%`.

### Code

```python
from decimal import Decimal

price = Decimal("19.99")
tax = price * Decimal("0.07")
total = price + tax
print(total)                    # 21.3893
print(total.quantize(Decimal("0.01")))  # 21.39
```

### Wrong approach

```python
price = 19.99
tax = price * 0.07              # 1.3993000000000002
```

### Execution Trace

```
Decimal("19.99") → exact decimal object (not IEEE float)
Multiply in decimal space → exact tax
float path → binary rounding error in tax
```

**DE rule:** store money as `Decimal` or integer cents in Python business logic.

---

## Key Takeaways

| Type | Mutable | When to Use |
|---|---|---|
| `int` | ❌ | Whole numbers, IDs, counts, timestamps |
| `float` | ❌ | Approximate decimals, scientific values (NOT money) |
| `complex` | ❌ | Mathematical/scientific computing |
| `bool` | ❌ | Flags, conditions, filtering |
| `str` | ❌ | Text, names, messages, keys |
| `bytes` | ❌ | Binary data, file I/O, network |
| `bytearray` | ✅ | Mutable binary data, buffers |
| `None` | ❌ | Missing values, no return, sentinel |

---

## Practice Problems

1. List **all** falsy values from memory.  
2. Show `0.1 + 0.2` and fix with `math.isclose` and with `Decimal`.  
3. Prove `isinstance(True, int)` and explain why `True + True == 2`.  
4. Encode `"café"` to UTF-8 bytes and explain `len(str)` vs `len(bytes)`.  
5. Explain why `if result is None` beats `if result == None`.  

---

## Interview Questions

**Beginner:** Why is `bool` a subclass of `int`? — Historical CPython design; `True==1`, `False==0`.  

**Intermediate:** All falsy values? — `False`, `0`, `0.0`, `0j`, `""`, `b""`, `[]`, `()`, `{}`, `set()`, `range(0)`, `None`.  

**Advanced:** PEP 393 flexible string representation? — Chooses 1/2/4-byte storage per string based on max character.  

---

## Professional Notes

- Pipeline schemas: distinguish **missing** (`None`) from **NaN** (float) from **empty string**.  
- JSON has no `Decimal` — convert at boundaries with explicit rules.  
- Use **`TIMESTAMPTZ`** in databases; Python `datetime` timezone rules in **Part 19**.  

---

## What's Next

**Part 5: Operators** — how operations bind to objects and short-circuit logic.

---

## Revision Checklist

- [ ] Can you explain why Python integers have unlimited precision?
- [ ] Can you explain why `0.1 + 0.2 != 0.3` and how to handle it?
- [ ] Can you explain why `bool` is a subclass of `int`?
- [ ] Can you list all falsy values in Python?
- [ ] Can you explain Python's flexible string representation (PEP 393)?
- [ ] Can you encode/decode between `str` and `bytes`?
- [ ] Can you explain why `is None` is preferred over `== None`?
- [ ] Can you explain the difference between `bytes` and `bytearray`?
- [ ] Can you use `Decimal` for precise financial calculations?
- [ ] Can you explain string immutability and its performance implications?

---

*Previous: [Part 3 — Variables, Objects, and References](part_03_variables_objects_references.md) | Next: [Part 5 — Operators](part_05_operators.md)*
