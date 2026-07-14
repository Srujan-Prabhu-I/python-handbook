# Part 26: Python Practical Toolkit & Collection Mastery

> **After previous chapters** you understand Python's internals. Now let's master the practical toolkit you use every day — strings, lists, dicts, built-ins, and common patterns. This is the 80/20 of real-world Python.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Python object model | 3 |
| Mutability and immutability | 3 |
| Data structures basics | 7 |
| Functions and control flow | 8-10 |
| Iteration concepts | 12 |

**Not in this chapter:** deep internals, memory models, or theory already covered.

---

## Learning Objectives

1. Fluently use core Python collections and their methods without docs
2. Master common built-in functions and utilities
3. Apply practical coding patterns for real-world tasks
4. Use Python effectively for data engineering workflows
5. Solve common interview problems quickly

---

## Section 1 — Strings

### Creation

```python
# Literals
s1 = "hello"
s2 = 'hello'
s3 = """multi-line
string"""

# Empty
empty = ""
```

### Indexing & Slicing

```python
s = "python"
s[0]       # 'p'
s[-1]      # 'n'
s[1:4]     # 'yth'
s[:3]      # 'pyt'
s[3:]      # 'hon'
s[::2]     # 'pto' (step 2)
s[::-1]    # 'nohtyp' (reverse)
```

### Membership Testing

```python
"y" in "python"      # True
"z" not in "python"  # True
```

### Concatenation & Repetition

```python
"hello" + " world"  # "hello world"
"ha" * 3            # "hahaha"
```

### Important Methods

#### split()
- **Purpose**: Split string into list by separator
- **Syntax**: `str.split(sep=None, maxsplit=-1)`
- **Return value**: New list of substrings
- **In-place?**: No (strings are immutable)
- **Example**:
  ```python
  "a,b,c".split(",")  # ['a', 'b', 'c']
  "hello   world".split()  # ['hello', 'world'] (splits on any whitespace)
  ```
- **Common mistake**: Forgetting that `split()` without args splits on any whitespace, not just spaces
- **Real-world use case**: Parse CSV fields, tokenize log lines

#### rsplit()
- **Purpose**: Split string from right to left
- **Syntax**: `str.rsplit(sep=None, maxsplit=-1)`
- **Return value**: New list of substrings
- **In-place?**: No
- **Example**:
  ```python
  "a,b,c,d".rsplit(",", maxsplit=2)  # ['a,b', 'c', 'd']
  ```
- **Common mistake**: Using when `split()` is sufficient
- **Real-world use case**: Split file paths from the end

#### join()
- **Purpose**: Join iterable of strings into one string
- **Syntax**: `separator.join(iterable)`
- **Return value**: New string
- **In-place?**: No
- **Example**:
  ```python
  ",".join(["a", "b", "c"])  # "a,b,c"
  " ".join(["hello", "world"])  # "hello world"
  ```
- **Common mistake**: Trying to join non-string elements (convert first!)
- **Real-world use case**: Build CSV lines, construct log messages

#### strip()
- **Purpose**: Remove leading/trailing characters (default: whitespace)
- **Syntax**: `str.strip(chars=None)`
- **Return value**: New string
- **In-place?**: No
- **Example**:
  ```python
  "  hello  ".strip()  # "hello"
  "***test***".strip("*")  # "test"
  ```
- **Common mistake**: Thinking it removes characters from middle
- **Real-world use case**: Clean CSV fields, trim user input

#### replace()
- **Purpose**: Replace occurrences of substring with new string
- **Syntax**: `str.replace(old, new, count=-1)`
- **Return value**: New string
- **In-place?**: No
- **Example**:
  ```python
  "hello world".replace("world", "python")  # "hello python"
  ```
- **Common mistake**: Forgetting count parameter limits replacements
- **Real-world use case**: Clean text, replace placeholders

#### lower(), upper(), title(), capitalize()
- **Purpose**: Change case of string
- **Syntax**: `str.lower()`, `str.upper()`, `str.title()`, `str.capitalize()`
- **Return value**: New string
- **In-place?**: No
- **Example**:
  ```python
  "Hello".lower()      # "hello"
  "hello".upper()      # "HELLO"
  "hello world".title()  # "Hello World"
  "hello world".capitalize()  # "Hello world"
  ```
- **Common mistake**: `title()` capitalizes every word, not just first
- **Real-world use case**: Normalize user input, format names

#### startswith(), endswith()
- **Purpose**: Check if string starts/ends with substring
- **Syntax**: `str.startswith(prefix)`, `str.endswith(suffix)`
- **Return value**: Boolean
- **In-place?**: No
- **Example**:
  ```python
  "test.csv".startswith("test")  # True
  "test.csv".endswith(".csv")    # True
  ```
- **Common mistake**: Case-sensitive! Normalize first if needed
- **Real-world use case**: Filter files by extension

#### find(), rfind(), count()
- **Purpose**: Find substring position or count occurrences
- **Syntax**: `str.find(sub)`, `str.rfind(sub)`, `str.count(sub)`
- **Return value**: `find()` returns index (-1 if not found), `count()` returns integer
- **In-place?**: No
- **Example**:
  ```python
  "python".find("t")  # 2
  "python".rfind("t")  # 2
  "python".count("t")  # 1
  ```
- **Common mistake**: Using `find()` and checking for 0 instead of -1
- **Real-world use case**: Search for keywords in text

#### isalpha(), isdigit(), isalnum(), isspace()
- **Purpose**: Check string content type
- **Syntax**: `str.isalpha()`, `str.isdigit()`, `str.isalnum()`, `str.isspace()`
- **Return value**: Boolean
- **In-place?**: No
- **Example**:
  ```python
  "hello".isalpha()  # True
  "123".isdigit()    # True
  "hello123".isalnum()  # True
  "   ".isspace()    # True
  ```
- **Common mistake**: Empty string returns False for all
- **Real-world use case**: Validate user input, clean data

#### zfill(), ljust(), rjust(), center()
- **Purpose**: Pad string to specified width
- **Syntax**: `str.zfill(width)`, `str.ljust(width, fillchar)`, `str.rjust(width, fillchar)`, `str.center(width, fillchar)`
- **Return value**: New string
- **In-place?**: No
- **Example**:
  ```python
  "42".zfill(5)        # "00042"
  "hello".ljust(10)    # "hello     "
  "hello".rjust(10, "-")  # "-----hello"
  "hello".center(10, "*")  # "**hello***"
  ```
- **Common mistake**: `zfill()` only pads with zeros
- **Real-world use case**: Format numbers, align text in reports

### Real-world Text Processing Example

```python
def clean_log_line(line):
    """Clean and parse a log line."""
    line = line.strip()
    if not line:
        return None
    parts = line.split()
    return {
        "timestamp": parts[0],
        "level": parts[1],
        "message": " ".join(parts[2:])
    }
```

---

## Section 2 — Lists

### Creation

```python
# Literal
lst = [1, 2, 3]

# Empty
empty = []

# From iterable
list("hello")  # ['h', 'e', 'l', 'l', 'o']
```

### Indexing & Slicing

Same as strings, but lists are mutable!

```python
lst = [1, 2, 3, 4, 5]
lst[0] = 10  # Works!
lst[1:3] = [20, 30]  # Replace slice
```

### Traversal

```python
# For loop
for item in lst:
    print(item)

# With index
for i, item in enumerate(lst):
    print(i, item)
```

### Important Methods

#### append()
- **Purpose**: Add single item to end of list
- **Syntax**: `list.append(item)`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  lst = [1, 2]
  lst.append(3)  # lst becomes [1, 2, 3]
  ```
- **Common mistake**: Using append() instead of extend() for multiple items
- **Real-world use case**: Build list incrementally

#### extend()
- **Purpose**: Add multiple items from iterable to end
- **Syntax**: `list.extend(iterable)`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  lst = [1, 2]
  lst.extend([3, 4])  # lst becomes [1, 2, 3, 4]
  ```
- **Common mistake**: Passing a single non-iterable (causes error)
- **Real-world use case**: Combine two lists

#### insert()
- **Purpose**: Insert item at specific index
- **Syntax**: `list.insert(index, item)`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  lst = [1, 3]
  lst.insert(1, 2)  # lst becomes [1, 2, 3]
  ```
- **Common mistake**: O(n) time complexity for insertions at beginning
- **Real-world use case**: Add item at specific position

#### remove()
- **Purpose**: Remove first occurrence of value
- **Syntax**: `list.remove(value)`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  lst = [1, 2, 3, 2]
  lst.remove(2)  # lst becomes [1, 3, 2]
  ```
- **Common mistake**: Raises ValueError if value not found
- **Real-world use case**: Remove specific item

#### pop()
- **Purpose**: Remove and return item at index (default last)
- **Syntax**: `list.pop(index=-1)`
- **Return value**: The removed item
- **In-place?**: Yes
- **Example**:
  ```python
  lst = [1, 2, 3]
  item = lst.pop()  # item is 3, lst becomes [1, 2]
  lst.pop(0)  # returns 1, lst becomes [2]
  ```
- **Common mistake**: Raises IndexError if index out of range
- **Real-world use case**: Stack/queue operations

#### clear()
- **Purpose**: Remove all items from list
- **Syntax**: `list.clear()`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  lst = [1, 2, 3]
  lst.clear()  # lst becomes []
  ```
- **Common mistake**: Confusing with reassigning to empty list
- **Real-world use case**: Reset list

#### copy()
- **Purpose**: Create shallow copy of list
- **Syntax**: `list.copy()`
- **Return value**: New list
- **In-place?**: No
- **Example**:
  ```python
  lst = [1, 2, 3]
  copy = lst.copy()
  ```
- **Common mistake**: Shallow copy (nested objects are still references)
- **Real-world use case**: Duplicate list without modifying original

#### count()
- **Purpose**: Count occurrences of value
- **Syntax**: `list.count(value)`
- **Return value**: Integer
- **In-place?**: No
- **Example**:
  ```python
  lst = [1, 2, 2, 3]
  lst.count(2)  # 2
  ```
- **Common mistake**: O(n) time complexity
- **Real-world use case**: Count frequencies

#### index()
- **Purpose**: Find index of first occurrence of value
- **Syntax**: `list.index(value)`
- **Return value**: Integer index
- **In-place?**: No
- **Example**:
  ```python
  lst = [1, 2, 3]
  lst.index(2)  # 1
  ```
- **Common mistake**: Raises ValueError if value not found
- **Real-world use case**: Find position of item

#### reverse()
- **Purpose**: Reverse list in-place
- **Syntax**: `list.reverse()`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  lst = [1, 2, 3]
  lst.reverse()  # lst becomes [3, 2, 1]
  ```
- **Common mistake**: Confusing with `reversed()` (returns iterator)
- **Real-world use case**: Reverse order

#### sort()
- **Purpose**: Sort list in-place
- **Syntax**: `list.sort(key=None, reverse=False)`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  lst = [3, 1, 2]
  lst.sort()  # lst becomes [1, 2, 3]
  ```
- **Common mistake**: Modifies original list
- **Real-world use case**: Sort data

#### sort() vs sorted()
- **`sort()`**: In-place method, returns None, modifies original list
- **`sorted()`**: Built-in function, returns new sorted list, leaves original intact
- **Use `sort()`** when you don't need original list anymore
- **Use `sorted()`** when you need to keep original or want sorted copy
- **Example**:
  ```python
  original = [3, 1, 2]
  original.sort()  # original becomes [1, 2, 3]
  # vs
  original = [3, 1, 2]
  sorted_list = sorted(original)  # sorted_list is [1,2,3], original unchanged
  ```

#### List Comprehensions

```python
# Basic
[x * 2 for x in [1, 2, 3]]  # [2, 4, 6]

# With condition
[x for x in [1, 2, 3, 4] if x % 2 == 0]  # [2, 4]

# Nested
[(i, j) for i in [1, 2] for j in [3, 4]]  # [(1, 3), (1, 4), (2, 3), (2, 4)]
```

### Practical Patterns

```python
# Build list incrementally
result = []
for item in iterable:
    result.append(process(item))

# Filter and transform
evens_squared = [x**2 for x in numbers if x % 2 == 0]
```

---

## Section 3 — Tuples

### Creation

```python
t = (1, 2, 3)
t = 1, 2, 3  # Packing (parens optional)
```

### Single-element Tuples

```python
single = (1,)    # ✅ This is a tuple
not_a_tuple = (1) # ❌ This is just an integer (parentheses for grouping)
```

**Why the comma matters**: Parentheses in Python are also used for grouping expressions. A single value in parentheses is just that value — the comma is what makes it a tuple.

### Packing & Unpacking

```python
# Packing
point = (10, 20)

# Unpacking
x, y = point

# Unpacking with *
first, *rest = [1, 2, 3, 4]  # first=1, rest=[2,3,4]

# Swap variables
a, b = b, a
```

### Tuple Methods

Tuples have only `count()` and `index()`.

```python
t = (1, 2, 2, 3)
t.count(2)  # 2
t.index(2)  # 1
```

### Practical Use Cases

- Return multiple values from functions
- Immutable data (safe as dict keys)
- Fixed collections (coordinates, RGB colors)

---

## Section 4 — Sets

### Creation

```python
s = {1, 2, 3}
s = set([1, 2, 3])
empty = set()  # NOT {} — that's dict!
```

### Methods

#### add()
- **Purpose**: Add single element to set
- **Syntax**: `set.add(element)`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  s = {1, 2}
  s.add(3)  # {1, 2, 3}
  ```
- **Common mistake**: Adding existing element does nothing
- **Real-world use case**: Collect unique items

#### remove()
- **Purpose**: Remove element (raises KeyError if not found)
- **Syntax**: `set.remove(element)`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  s = {1, 2, 3}
  s.remove(2)  # {1, 3}
  ```
- **Common mistake**: Raises error if element not present
- **Real-world use case**: Remove specific element

#### discard()
- **Purpose**: Remove element (no error if not found)
- **Syntax**: `set.discard(element)`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  s = {1, 2, 3}
  s.discard(4)  # No error
  ```
- **Common mistake**: None (safe operation)
- **Real-world use case**: Safely remove element

#### pop()
- **Purpose**: Remove and return arbitrary element
- **Syntax**: `set.pop()`
- **Return value**: The removed element
- **In-place?**: Yes
- **Example**:
  ```python
  s = {1, 2, 3}
  item = s.pop()  # item is some element, set smaller
  ```
- **Common mistake**: Raises KeyError if set empty
- **Real-world use case**: Process and remove elements

#### update()
- **Purpose**: Add multiple elements from iterable
- **Syntax**: `set.update(iterable)`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  s = {1, 2}
  s.update([3, 4])  # {1, 2, 3, 4}
  ```
- **Common mistake**: Same as add() but for multiple elements
- **Real-world use case**: Combine sets

### Set Operations: New Set vs In-place

#### Operations returning new set (no modification)
```python
a = {1, 2, 3}
b = {3, 4, 5}

a | b  # Union: {1, 2, 3, 4, 5}
a & b  # Intersection: {3}
a - b  # Difference: {1, 2}
a ^ b  # Symmetric difference: {1, 2, 4, 5}
```

#### In-place operations (modify set)
```python
a = {1, 2, 3}
b = {3, 4, 5}

a.update(b)               # Same as a |= b → a becomes {1,2,3,4,5}
a.intersection_update(b)  # Same as a &= b → keep only common elements
a.difference_update(b)    # Same as a -= b → remove elements in b
a.symmetric_difference_update(b)  # Same as a ^= b → keep only non-common
```

### Deduplication Pattern

```python
# Remove duplicates while preserving order (Python 3.7+)
items = [1, 2, 2, 3, 1, 4]
unique = list(dict.fromkeys(items))  # [1, 2, 3, 4]
```

---

## Section 5 — Dictionaries

### Creation

```python
d = {"key1": "value1", "key2": "value2"}
d = dict(key1="value1", key2="value2")
empty = {}
```

### Access & Update

```python
d = {"name": "Alice", "age": 30}
d["name"]  # "Alice"
d["age"] = 31  # Update
d["city"] = "NY"  # Add new key
```

### Methods

#### get()
- **Purpose**: Safely get value (returns default if key missing)
- **Syntax**: `dict.get(key, default=None)`
- **Return value**: Value or default
- **In-place?**: No
- **Example**:
  ```python
  d.get("name")  # "Alice"
  d.get("salary", 0)  # 0 (default instead of KeyError)
  ```
- **Common mistake**: Forgetting default parameter
- **Real-world use case**: Safe lookups with defaults

#### keys(), values(), items()
- **Purpose**: Get view objects of keys, values, or key-value pairs
- **Syntax**: `dict.keys()`, `dict.values()`, `dict.items()`
- **Return value**: View objects
- **In-place?**: No
- **Example**:
  ```python
  d = {"a": 1, "b": 2}
  list(d.keys())   # ['a', 'b']
  list(d.values()) # [1, 2]
  list(d.items())  # [('a', 1), ('b', 2)]
  ```
- **Common mistake**: Views reflect changes to dict
- **Real-world use case**: Iterate over dict contents

#### pop()
- **Purpose**: Remove and return value for key
- **Syntax**: `dict.pop(key, default)`
- **Return value**: Value or default
- **In-place?**: Yes
- **Example**:
  ```python
  d = {"a": 1, "b": 2}
  d.pop("a")  # returns 1, d becomes {"b": 2}
  ```
- **Common mistake**: Raises KeyError if key missing and no default
- **Real-world use case**: Remove and retrieve item

#### popitem()
- **Purpose**: Remove and return last key-value pair (Python 3.7+)
- **Syntax**: `dict.popitem()`
- **Return value**: Tuple (key, value)
- **In-place?**: Yes
- **Example**:
  ```python
  d = {"a": 1, "b": 2}
  d.popitem()  # returns ('b', 2)
  ```
- **Common mistake**: Raises KeyError if dict empty
- **Real-world use case**: LIFO operations

#### update()
- **Purpose**: Merge another dict or iterable into this dict
- **Syntax**: `dict.update(other)`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  d = {"a": 1}
  d.update({"b": 2, "c": 3})  # d becomes {"a": 1, "b": 2, "c": 3}
  ```
- **Common mistake**: Overwrites existing keys
- **Real-world use case**: Merge dicts

#### setdefault()
- **Purpose**: Get value, set default if missing
- **Syntax**: `dict.setdefault(key, default=None)`
- **Return value**: Value (existing or new default)
- **In-place?**: Yes (adds key if missing)
- **Example**:
  ```python
  d = {}
  d.setdefault("count", 0)  # returns 0, d now {'count': 0}
  ```
- **Common mistake**: Same as get() but modifies dict
- **Real-world use case**: Grouping data

#### copy()
- **Purpose**: Create shallow copy
- **Syntax**: `dict.copy()`
- **Return value**: New dict
- **In-place?**: No
- **Example**:
  ```python
  d = {"a": 1}
  copy = d.copy()
  ```
- **Common mistake**: Shallow copy
- **Real-world use case**: Duplicate dict

#### clear()
- **Purpose**: Remove all items
- **Syntax**: `dict.clear()`
- **Return value**: None
- **In-place?**: Yes
- **Example**:
  ```python
  d = {"a": 1}
  d.clear()  # d becomes {}
  ```
- **Common mistake**: Same as list.clear()
- **Real-world use case**: Reset dict

### Dictionary Merge Operators (Python 3.9+)
- **`|`**: Returns new merged dict (no modification)
- **`|=`**: In-place merge
- **Overwrite behavior**: When keys conflict, right-hand side wins
- **Example**:
  ```python
  d1 = {"a": 1, "b": 2}
  d2 = {"b": 20, "c": 3}
  
  merged = d1 | d2  # {"a": 1, "b": 20, "c": 3} (d1 and d2 unchanged)
  
  d1 |= d2  # d1 now becomes {"a": 1, "b": 20, "c": 3}
  ```

### Frequency Counting

```python
def count_frequency(items):
    freq = {}
    for item in items:
        freq[item] = freq.get(item, 0) + 1
    return freq
```

### Grouping

```python
def group_by(items, key_func):
    groups = {}
    for item in items:
        key = key_func(item)
        groups.setdefault(key, []).append(item)
    return groups
```

---

## Section 6 — Iteration Toolkit

### range()
- **Purpose**: Generate sequence of numbers efficiently
- **Syntax**: `range(start, stop, step)`
- **Return value**: Range object
- **In-place?**: No
- **Example**:
  ```python
  list(range(5))        # [0, 1, 2, 3, 4]
  list(range(2, 7))     # [2, 3, 4, 5, 6]
  list(range(0, 10, 2)) # [0, 2, 4, 6, 8]
  ```
- **Common mistake**: Doesn't include stop value
- **Real-world use case**: Loop specific number of times
- **Interview note**: Memory efficient — doesn't create entire list

### enumerate()
- **Purpose**: Get index and value while iterating
- **Syntax**: `enumerate(iterable, start=0)`
- **Return value**: Enumerate object (yields (index, value) tuples)
- **In-place?**: No
- **Example**:
  ```python
  for i, char in enumerate("abc"):
      print(i, char)  # 0 a, 1 b, 2 c
  ```
- **Common mistake**: Forgetting start parameter
- **Real-world use case**: Track position in loop

### zip()
- **Purpose**: Pair elements from multiple iterables
- **Syntax**: `zip(*iterables)`
- **Return value**: Zip object (yields tuples)
- **In-place?**: No
- **Example**:
  ```python
  names = ["Alice", "Bob"]
  ages = [30, 25]
  list(zip(names, ages))  # [('Alice', 30), ('Bob', 25)]
  ```
- **Common mistake**: Stops at shortest iterable
- **Real-world use case**: Combine parallel lists

### reversed()
- **Purpose**: Iterate in reverse order
- **Syntax**: `reversed(sequence)`
- **Return value**: Reversed iterator
- **In-place?**: No
- **Example**:
  ```python
  for item in reversed([1, 2, 3]):
      print(item)  # 3, 2, 1
  ```
- **Common mistake**: Confusing with list.reverse()
- **Real-world use case**: Reverse traversal

### sorted()
- **Purpose**: Return new sorted list
- **Syntax**: `sorted(iterable, key=None, reverse=False)`
- **Return value**: New sorted list
- **In-place?**: No
- **Example**:
  ```python
  sorted([3, 1, 2])  # [1, 2, 3]
  sorted(["apple", "banana", "cherry"], key=len)  # ['apple', 'cherry', 'banana']
  ```
- **Common mistake**: See sort() vs sorted()
- **Real-world use case**: Get sorted copy

---

## Section 7 — Essential Built-in Functions

### len()
- **Purpose**: Get length of iterable
- **Syntax**: `len(iterable)`
- **Return value**: Integer
- **In-place?**: No
- **Example**:
  ```python
  len("hello")  # 5
  len([1, 2, 3])  # 3
  ```
- **Common mistake**: Calling on non-iterable raises TypeError
- **Real-world use case**: Check if collection empty

### min(), max()
- **Purpose**: Get minimum/maximum value
- **Syntax**: `min(iterable, key=None)`, `max(iterable, key=None)`
- **Return value**: The minimum/maximum element
- **In-place?**: No
- **Example**:
  ```python
  min([3, 1, 2])  # 1
  max([3, 1, 2])  # 3
  max(["a", "bb", "ccc"], key=len)  # "ccc"
  ```
- **Common mistake**: Empty iterable raises ValueError
- **Real-world use case**: Find extremes

### sum()
- **Purpose**: Sum iterable of numbers
- **Syntax**: `sum(iterable, start=0)`
- **Return value**: Sum
- **In-place?**: No
- **Example**:
  ```python
  sum([1, 2, 3])  # 6
  sum([1, 2, 3], start=10)  # 16
  ```
- **Common mistake**: Doesn't work with strings (use join)
- **Real-world use case**: Calculate totals

### abs()
- **Purpose**: Absolute value
- **Syntax**: `abs(number)`
- **Return value**: Absolute value
- **In-place?**: No
- **Example**:
  ```python
  abs(-5)  # 5
  abs(3.14)  # 3.14
  ```
- **Common mistake**: None (simple operation)
- **Real-world use case**: Distance calculations

### round()
- **Purpose**: Round number to specified decimal places
- **Syntax**: `round(number, ndigits=None)`
- **Return value**: Rounded number
- **Example**: `round(3.14159, 2) → 3.14`
- **Common mistake**: "Bankers rounding" (rounds to nearest even)
- **When to use**: Quick rounding; use f-strings for display formatting
- **vs f-string formatting**:
  ```python
  value = 3.14159
  rounded = round(value, 2)  # 3.14 (numeric value)
  formatted = f"{value:.2f}"  # "3.14" (string for display)
  ```
- **Real-world use case**: Rounding calculations

### pow()
- **Purpose**: Exponentiation
- **Syntax**: `pow(base, exp, mod=None)`
- **Return value**: base ** exp (or mod result if mod given)
- **In-place?**: No
- **Example**:
  ```python
  pow(2, 3)  # 8
  pow(2, 3, 5)  # 3 (8 mod 5)
  ```
- **Common mistake**: Using `**` operator is usually clearer for simple cases
- **Real-world use case**: Exponents, modular arithmetic

### divmod()
- **Purpose**: Get quotient and remainder at once
- **Syntax**: `divmod(x, y)`
- **Return value**: Tuple (quotient, remainder)
- **In-place?**: No
- **Example**:
  ```python
  divmod(10, 3)  # (3, 1)
  quotient, remainder = divmod(10, 3)
  ```
- **Common mistake**: Division by zero raises ZeroDivisionError
- **Real-world use case**: Division with remainder, time conversion

### any(), all()
- **Purpose**: Check truthiness of elements
- **Syntax**: `any(iterable)`, `all(iterable)`
- **Return value**: Boolean
- **In-place?**: No
- **Example**:
  ```python
  any([False, True, False])  # True
  all([True, True, True])    # True
  any([])  # False (empty iterable)
  all([])  # True (empty iterable)
  ```
- **Common mistake**: Empty iterable: all() returns True, any() returns False
- **Real-world use case**: Validate conditions

### type(), isinstance()
- **Purpose**: Check type of object
- **Syntax**: `type(obj)`, `isinstance(obj, class_or_tuple)`
- **Return value**: type object or boolean
- **In-place?**: No
- **Example**:
  ```python
  type(5)  # <class 'int'>
  isinstance(5, int)  # True
  isinstance(5, (int, float))  # True (check multiple types)
  ```
- **Common mistake**: Use isinstance() instead of type() for inheritance support
- **Real-world use case**: Validate inputs

---

## Section 8 — Numeric & Math Toolkit

### Basic Operations

```python
5 + 2  # 7
5 - 2  # 3
5 * 2  # 10
5 / 2  # 2.5
5 // 2 # 2 (floor division)
5 % 2  # 1 (modulus)
5 ** 2 # 25 (exponent)
```

### Floating-point Considerations

```python
# ❌ Bad comparison
0.1 + 0.2 == 0.3  # False (floating-point precision error)

# ✅ Safe comparison
import math
math.isclose(0.1 + 0.2, 0.3)  # True
```

### math Module

```python
import math

math.sqrt(16)    # 4.0 (square root)
math.ceil(3.1)   # 4 (round up)
math.floor(3.9)  # 3 (round down)
math.factorial(5) # 120 (5!)
math.gcd(12, 18) # 6 (greatest common divisor)
math.pi           # 3.1415926535...
math.e            # 2.718281828...
```

---

## Section 9 — Formatting & Display

### f-strings in Depth

```python
price = 1234.5678
percentage = 0.856

# Fixed decimal places
f"{price:.2f}"  # "1234.57"
f"{price:.3f}"  # "1234.568"

# Percentages
f"{percentage:.1%}"  # "85.6%"

# Thousands separator
f"{price:,.2f}"  # "1,234.57"

# Integer padding
f"{42:05d}"  # "00042"

# Alignment
f"{'hello':<10}"  # "hello     " (left)
f"{'hello':>10}"  # "     hello" (right)
f"{'hello':^10}"  # "  hello   " (center)
```

---

## Section 10 — Type Conversion

```python
int("42")        # 42
float("3.14")    # 3.14
str(42)          # "42"
bool(0)          # False
list("hello")    # ['h', 'e', 'l', 'l', 'o']
tuple([1, 2])    # (1, 2)
set([1, 2, 2])   # {1, 2}
dict([(1, 2), (3, 4)])  # {1: 2, 3: 4}
```

---

## Section 11 — Random Module Essentials

```python
import random

random.random()        # Float between 0.0 and 1.0
random.randint(1, 10)  # Integer from 1 to 10 inclusive
random.choice([1, 2, 3])  # Random element from list
random.sample([1, 2, 3, 4, 5], 3)  # 3 unique random elements
lst = [1, 2, 3, 4]
random.shuffle(lst)  # Shuffle list in-place
```

---

## Section 12 — Datetime Essentials

```python
from datetime import datetime, date, timedelta

# Current date and time
now = datetime.now()
today = date.today()

# Formatting
now.strftime("%Y-%m-%d %H:%M:%S")  # "2026-06-05 14:30:00"

# Parsing
dt = datetime.strptime("2026-06-05", "%Y-%m-%d")

# Arithmetic
tomorrow = today + timedelta(days=1)
week_ago = today - timedelta(weeks=1)
```

---

## Section 13 — File & Path Essentials

### Basic File I/O

```python
# Read entire file
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()

# Write
with open("file.txt", "w", encoding="utf-8") as f:
    f.write("hello")

# Append
with open("file.txt", "a", encoding="utf-8") as f:
    f.write("\nworld")

# Read lines
with open("file.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
```

### pathlib Basics

```python
from pathlib import Path

path = Path("data") / "input.csv"
print(path.exists())
print(path.is_file())

# Create directories safely (recursive)
output_dir = Path("output") / "data"
output_dir.mkdir(parents=True, exist_ok=True)
```
- **`parents=True`**: Creates parent directories if needed
- **`exist_ok=True`**: Doesn't raise error if directory already exists
- **Real-world use case**: Prepare output directories

---

## Section 14 — Command-Line Basics

### sys.argv and sys.exit()
- **Purpose**: Access command-line arguments and exit scripts
- **Syntax**: `sys.argv` (list), `sys.exit(code=0)`
- **Return value**: sys.argv is list, sys.exit() terminates program
- **In-place?**: No (but sys.exit() terminates program)
- **Example**:
  ```python
  import sys
  
  # sys.argv: List of command-line arguments
  # sys.argv[0] is script name
  print("Arguments:", sys.argv)
  
  # sys.exit(): Exit with status code
  if len(sys.argv) < 2:
      print("Usage: python script.py <arg>")
      sys.exit(1)  # Exit with error code 1
  
  # Example: Simple CLI tool
  name = sys.argv[1]
  print(f"Hello, {name}!")
  sys.exit(0)  # Success
  ```
- **Common mistake**: Forgetting sys.argv[0] is script name (not first argument)
- **Real-world use case**: Create CLI scripts

---

## Section 15 — Interactive Exploration

### dir() and help()
- **Purpose**: Explore object attributes and get documentation
- **Syntax**: `dir(object)`, `help(object)`
- **Return value**: dir() returns list of names, help() displays documentation
- **In-place?**: No
- **Example**:
  ```python
  # dir(): List attributes/methods of object
  x = "hello"
  print(dir(x))  # Shows all string methods
  
  # help(): Get documentation
  help(str.split)  # Shows help for split method
  help(str)        # Shows help for entire str class
  ```
- **Common mistake**: Forgetting these exist when stuck with unfamiliar objects
- **Real-world use case**: Explore unknown objects, learn methods without docs

---

## Section 16 — Collections Module Essentials

### Counter
- **Purpose**: Count hashable objects
- **Syntax**: `collections.Counter(iterable)`
- **Return value**: Counter object (dict subclass)
- **In-place?**: No
- **Example**:
  ```python
  from collections import Counter
  counts = Counter(["a", "b", "a", "c", "a", "b"])
  print(counts)  # Counter({'a': 3, 'b': 2, 'c': 1})
  print(counts.most_common(2))  # [('a', 3), ('b', 2)]
  ```
- **Common mistake**: Counter returns 0 for missing keys (no KeyError)
- **Real-world use case**: Frequency counting problems, count occurrences in datasets

### defaultdict
- **Purpose**: Dict with default values for missing keys
- **Syntax**: `collections.defaultdict(default_factory)`
- **Return value**: defaultdict object
- **In-place?**: No (but creates default values on access)
- **Example**:
  ```python
  from collections import defaultdict
  groups = defaultdict(list)
  data = [{"type": "A", "val": 1}, {"type": "B", "val": 2}, {"type": "A", "val": 3}]
  for item in data:
      groups[item["type"]].append(item)
  ```
- **Common mistake**: Forgetting that default_factory is called (pass list, not list())
- **Real-world use case**: Grouping problems, group data by key

### deque
- **Purpose**: Double-ended queue (fast appends/pops from both ends)
- **Syntax**: `collections.deque(iterable, maxlen=None)`
- **Return value**: deque object
- **In-place?**: Yes
- **Example**:
  ```python
  from collections import deque
  dq = deque([1, 2, 3])
  dq.append(4)        # Add to right
  dq.appendleft(0)    # Add to left
  dq.pop()            # Remove from right
  dq.popleft()        # Remove from left
  ```
- **Common mistake**: Using list for queue (O(n) pop from front) vs deque (O(1))
- **Real-world use case**: Queue/stack problems, sliding window, efficient data processing

---

## Section 17 — Sorting Toolkit

### sorted() and sort() with key and reverse
- **Purpose**: Sort iterables (sorted returns new, sort modifies in-place)
- **Syntax**: `sorted(iterable, key=None, reverse=False)`, `list.sort(key=None, reverse=False)`
- **Return value**: sorted() returns new list, sort() returns None
- **In-place?**: sorted() is No, sort() is Yes
- **Example**:
  ```python
  # Basic sorted
  numbers = [3, 1, 4, 1, 5]
  sorted_numbers = sorted(numbers)  # [1, 1, 3, 4, 5]
  
  # Sort by key (length)
  words = ["apple", "banana", "cherry", "date"]
  sorted_by_length = sorted(words, key=len)  # ['date', 'apple', 'banana', 'cherry']
  
  # Sort by custom key
  people = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}, {"name": "Charlie", "age": 35}]
  sorted_by_age = sorted(people, key=lambda p: p["age"])
  
  # Reverse sort
  sorted_reverse = sorted(numbers, reverse=True)  # [5, 4, 3, 1, 1]
  
  # In-place sort
  numbers.sort()  # modifies original list
  ```
- **Common mistake**: Confusing sorted() (returns new) vs sort() (in-place)
- **Real-world use case**: Sort data for display, analysis

---

## Section 18 — Lambda Essentials

### Lambdas with sorted(), max(), min()
- **Purpose**: Anonymous functions for short, one-off use
- **Syntax**: `lambda arguments: expression`
- **Return value**: Function object
- **In-place?**: N/A (creates function)
- **Example**:
  ```python
  # Simple lambda: anonymous function
  add = lambda x, y: x + y
  print(add(2, 3))  # 5
  
  # With sorted()
  people = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
  sorted_people = sorted(people, key=lambda p: p["age"])
  
  # With max()
  oldest = max(people, key=lambda p: p["age"])
  ```
- **Common mistake**: Using lambdas for complex logic (use def instead)
- **Real-world use case**: Key functions for sorting, filtering

---

## Section 19 — Common Python Idioms

```python
# Swap variables
a, b = b, a

# Reverse list
reversed_list = my_list[::-1]

# Safe get with default
value = my_dict.get(key, default)

# Check if collection empty
if not my_list:  # True if empty

# Iterate with index
for i, item in enumerate(my_list):
    pass

# Iterate over multiple lists
for name, age in zip(names, ages):
    pass

# Count with Counter
from collections import Counter
counts = Counter(my_list)

# Group with defaultdict
from collections import defaultdict
groups = defaultdict(list)
```

---

## Section 20 — Most Common Python Patterns

### Frequency Counting

```python
from collections import Counter

counts = Counter(["a", "b", "a", "c", "a", "b"])
print(counts)  # Counter({'a': 3, 'b': 2, 'c': 1})
```

### Deduplication

```python
items = [1, 2, 2, 3, 1, 4]
unique = list(set(items))  # Order not preserved
unique_ordered = list(dict.fromkeys(items))  # Order preserved
```

### Finding Maximums

```python
data = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
oldest = max(data, key=lambda x: x["age"])
```

### Sorting Custom Data

```python
sorted_data = sorted(data, key=lambda x: x["age"], reverse=True)
```

### Grouping Data

```python
from collections import defaultdict

data = [{"type": "A", "val": 1}, {"type": "B", "val": 2}, {"type": "A", "val": 3}]
groups = defaultdict(list)
for item in data:
    groups[item["type"]].append(item)
```

---

## Section 21 — Data Engineering Toolkit

### CSV Processing

```python
import csv

# Read CSV
with open("data.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        process(row)

# Write CSV
with open("output.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["col1", "col2"])
    writer.writeheader()
    writer.writerows(data)
```

### Log Processing

```python
def process_logs(log_path):
    errors = []
    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if "ERROR" in line:
                errors.append(line)
    return errors
```

### ETL Pipeline Example

```python
def etl_pipeline():
    # Extract
    raw_data = read_csv("input.csv")
    
    # Transform
    cleaned = clean_data(raw_data)
    transformed = transform_data(cleaned)
    
    # Load
    write_csv(transformed, "output.csv")
```

---

## Common Mistakes

1. **Modifying list while iterating**: Create a copy or iterate backwards
2. **Using `==` for float comparison**: Use `math.isclose()`
3. **Forgetting comma in single-element tuple**: `(1,)` not `(1)`
4. **Using `remove()` in a loop**: Can skip elements
5. **Confusing `sort()` (in-place) and `sorted()` (returns new list)**: Know the difference!
6. **Shallow copies**: Nested objects still reference original
7. **Forgetting `encoding="utf-8"` in `open()`**: Causes issues with non-ASCII text

---

## Key Takeaways

| Concept | Key Takeaway |
|---|---|
| **Strings** | Immutable, use methods like `split`, `join`, `strip` |
| **Lists** | Mutable, use comprehensions, `append`, `extend` |
| **Tuples** | Immutable, great for unpacking and multiple returns |
| **Sets** | Fast membership testing, deduplication |
| **Dicts** | Key-value lookups, frequency counting, grouping |
| **Iteration** | Use `enumerate`, `zip`, `sorted` |
| **Built-ins** | `len`, `min`, `max`, `sum`, `any`, `all` |
| **f-strings** | Preferred for formatting |
| **Collections** | Use `Counter`, `defaultdict`, `deque` from `collections` |
| **Lambdas** | Great for key functions, keep them simple |

---

## Practice Problems

1. Use a list comprehension to get squares of even numbers from 1-10
2. Count frequency of words in a string using a dict and using Counter
3. Use `zip()` to pair two lists into a dict
4. Format `1234567.89` as `"$1,234,567.89"` using f-string
5. Use `datetime` to get date 30 days from today
6. Use `Counter` to find top 3 most common elements in a list
7. Sort a list of dicts by a specific key
8. Use `defaultdict` to group a list of items by category

---

## Interview Questions

**Beginner**: How do you remove duplicates from a list? — `set()` or `dict.fromkeys()`

**Beginner**: Explain difference between `append()` and `extend()` — `append` adds one item, `extend` adds many

**Intermediate**: How to safely compare floats? — Use `math.isclose()`

**Intermediate**: Explain `sort()` vs `sorted()` — in-place vs returns new list

**Intermediate**: What are lambdas used for? — Short anonymous functions as keys

**Advanced**: When to use `deque` vs `list`? — Fast appends/pops from both ends

---

## Professional Notes

- Always use `with` statement for file I/O
- Always specify `encoding="utf-8"` when opening files
- Prefer f-strings for formatting
- Use `collections` module for common patterns (Counter, defaultdict)
- Know time complexity of operations (e.g., `list.append()` is O(1), `list.insert(0)` is O(n))
- Use `dir()` and `help()` to explore objects
- Document your code!

---

## What's Next

Continue your Python mastery journey!

---

## Revision Checklist

- [ ] Can you use all string methods fluently?
- [ ] Can you use list comprehensions effectively?
- [ ] Can you count frequencies and group data with dicts and collections?
- [ ] Can you use `enumerate` and `zip` in loops?
- [ ] Can you format numbers and strings with f-strings?
- [ ] Can you handle dates and times with `datetime`?
- [ ] Can you read and write files safely?
- [ ] Can you apply common Python patterns to real problems?
- [ ] Can you use built-in functions without looking up docs?
- [ ] Can you use `collections` module utilities?
- [ ] Can you explain `sort()` vs `sorted()`?
- [ ] Can you use lambdas for sorting keys?
- [ ] Can you create directories safely with pathlib?
- [ ] Can you parse command-line arguments?

---

*Previous: [Part 25 — Final Master Revision](part_25_final_master_revision.md)*
