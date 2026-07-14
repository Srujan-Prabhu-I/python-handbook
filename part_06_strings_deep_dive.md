# Part 6: Strings Deep Dive

> **After Part 5** you can operate on values. **Strings** dominate ETL — logs, CSV fields, JSON, identifiers. This part covers Unicode, performance, formatting, and regex.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| `str` basics; immutability | 4 |
| Operators; `in` on strings | 5 |
| Truthiness; `None` for missing fields | 4 |

**Not in this chapter:** collections (**7**); file I/O (**14**).

---

## Learning Objectives

1. Distinguish Unicode, UTF-8, and Python `str`  
2. Use `join` instead of `+=` in loops  
3. Format with f-strings and specifiers  
4. Parse semi-structured text with `re`  

---

## 6.1 Unicode

### Formal Definition

**Unicode** is a universal character encoding standard that assigns a unique number (**code point**) to every character in every writing system — including Latin, Cyrillic, Chinese, Arabic, emoji, and mathematical symbols.

| Concept | Description | Example |
|---|---|---|
| **Code Point** | Unique number for each character | U+0041 = 'A', U+1F600 = '😀' |
| **Character Set** | The set of all defined characters | 154,998 characters (Unicode 16.0) |
| **Encoding** | How code points are stored as bytes | UTF-8, UTF-16, UTF-32 |

### Python 3 and Unicode

```python
# Python 3 strings are Unicode by default
s = "café"
print(len(s))        # 4 (4 Unicode characters)
print(s[3])          # 'é' (single character, not bytes)

# Unicode escapes
print("\u0041")      # 'A' (4-digit hex)
print("\U0001F600")  # '😀' (8-digit hex for code points > U+FFFF)
print("\N{SNAKE}")   # '🐍' (Unicode name)

# ord() and chr() — convert between character and code point
print(ord('A'))      # 65
print(chr(65))       # 'A'
print(ord('é'))      # 233
print(hex(ord('😀'))) # 0x1f600
```

---

## 6.2 UTF-8

### Formal Definition

**UTF-8** (Unicode Transformation Format — 8-bit) is a **variable-width** encoding that represents Unicode code points using 1 to 4 bytes. It is the **dominant encoding** on the web and in modern systems.

| Code Point Range | UTF-8 Bytes | Example |
|---|---|---|
| U+0000 to U+007F | 1 byte | ASCII characters: A, z, 0, @, space |
| U+0080 to U+07FF | 2 bytes | Latin accented: é, ñ, ü |
| U+0800 to U+FFFF | 3 bytes | CJK characters: 中, 日, 한 |
| U+10000 to U+10FFFF | 4 bytes | Emoji: 😀, 🐍, 🌍 |

### Encoding and Decoding

```python
# String (Unicode) → Bytes (UTF-8)
text = "café 🐍"
encoded = text.encode('utf-8')
print(encoded)          # b'caf\xc3\xa9 \xf0\x9f\x90\x8d'
print(len(text))        # 6 (characters)
print(len(encoded))     # 10 (bytes — é=2, 🐍=4)

# Bytes (UTF-8) → String (Unicode)
decoded = encoded.decode('utf-8')
print(decoded)          # "café 🐍"

# Handling encoding errors
bad_bytes = b'\xff\xfe'
# bad_bytes.decode('utf-8')              # UnicodeDecodeError!
safe = bad_bytes.decode('utf-8', errors='replace')   # '��'
safe = bad_bytes.decode('utf-8', errors='ignore')    # ''
```

### Data Engineering Relevance

```python
# CSV files may have different encodings
import csv

# ❌ Common bug — assuming UTF-8
# with open('data.csv') as f:    # May fail on non-UTF-8 files

# ✅ Specify encoding explicitly
with open('data.csv', encoding='utf-8') as f:
    reader = csv.reader(f)
    for row in reader:
        process(row)

# Detect encoding (useful for messy data sources)
# pip install chardet
import chardet
with open('mystery.csv', 'rb') as f:
    result = chardet.detect(f.read())
    print(result)    # {'encoding': 'ISO-8859-1', 'confidence': 0.73}
```

---

## 6.3 String Immutability

### Formal Definition

Python strings are **immutable** — once created, their contents cannot be changed. Any operation that appears to modify a string actually creates a **new string object**.

```python
s = "hello"
print(id(s))        # id_1

# This does NOT modify the string
s = s + " world"    # Creates NEW string, rebinds s
print(id(s))        # id_2 (DIFFERENT object!)

# Direct modification is impossible
# s[0] = 'H'        # TypeError: 'str' object does not support item assignment
```

### Performance Implications of Immutability

```python
# ❌ SLOW — O(n²) due to creating new string each iteration
result = ""
for word in words:      # 10,000 words
    result += word + " "  # Creates a new string EVERY iteration

# ✅ FAST — O(n) using join
result = " ".join(words)

# ✅ FAST — Using list then join
parts = []
for word in words:
    parts.append(word)   # Appending to list is O(1) amortized
result = " ".join(parts) # Single join at the end
```

### Why Strings Are Immutable

| Reason | Explanation |
|---|---|
| **Hashability** | Immutable strings can be used as dict keys and set members |
| **Interning** | Safe to share the same object for identical strings |
| **Thread Safety** | Multiple threads can read strings without locks |
| **Security** | String contents can't be tampered with after creation |

---

## 6.4 String Methods

### Comprehensive Reference

#### Searching and Testing

```python
s = "Data Engineering with Python"

# Find/Index
s.find("Engineering")        # 5 (returns -1 if not found)
s.index("Engineering")       # 5 (raises ValueError if not found)
s.rfind("in")                # 24 (searches from right)
s.count("in")                # 2

# Testing content
"hello123".isalnum()         # True (alphanumeric)
"hello".isalpha()            # True (alphabetic)
"12345".isdigit()            # True (digits)
"12345".isnumeric()          # True (numeric, includes Unicode numerics)
"   ".isspace()              # True (whitespace)
"Hello World".istitle()      # True (title case)
"HELLO".isupper()            # True
"hello".islower()            # True

# Prefix/Suffix
"data_2024.csv".startswith("data_")     # True
"data_2024.csv".endswith(".csv")        # True
"data_2024.csv".endswith((".csv", ".tsv", ".parquet"))  # True (tuple of suffixes)
```

#### Transforming

```python
# Case
"hello world".upper()        # "HELLO WORLD"
"HELLO WORLD".lower()        # "hello world"
"hello world".title()        # "Hello World"
"hello world".capitalize()   # "Hello world"
"Hello World".swapcase()     # "hELLO wORLD"
"hello".casefold()           # "hello" (aggressive lowercase for case-insensitive comparison)

# Alignment
"hello".center(20, '-')      # "-------hello--------"
"hello".ljust(20, '.')       # "hello..............."
"hello".rjust(20, '.')       # "...............hello"
"42".zfill(5)                # "00042"

# Stripping
"  hello  ".strip()          # "hello"
"  hello  ".lstrip()         # "hello  "
"  hello  ".rstrip()         # "  hello"
"***hello***".strip('*')     # "hello"
```

#### Splitting and Joining

```python
# Split
"a,b,c,d".split(",")              # ['a', 'b', 'c', 'd']
"a,b,c,d".split(",", maxsplit=2)  # ['a', 'b', 'c,d']
"hello world  test".split()       # ['hello', 'world', 'test'] (any whitespace)
"Line1\nLine2\nLine3".splitlines() # ['Line1', 'Line2', 'Line3']

# Join (the reverse of split)
",".join(['a', 'b', 'c'])         # "a,b,c"
"\n".join(lines)                   # Join with newlines
" | ".join(headers)                # "col1 | col2 | col3"

# Partition
"name=Alice".partition("=")       # ('name', '=', 'Alice')
"name=Alice=Bob".rpartition("=")  # ('name=Alice', '=', 'Bob')
```

#### Replacing and Translating

```python
# Replace
"hello world".replace("world", "Python")        # "hello Python"
"aabbcc".replace("b", "X", 1)                   # "aaXbcc" (max 1 replacement)

# Translate (character-level replacement — very fast)
table = str.maketrans("aeiou", "12345")
"hello world".translate(table)                   # "h2ll4 w4rld"

# Remove characters
table = str.maketrans("", "", "aeiou")
"hello world".translate(table)                   # "hll wrld"
```

---

## 6.5 String Formatting

### Three Approaches (Historical Evolution)

#### 1. % Formatting (Old Style — Avoid)

```python
name = "Alice"
age = 30
print("Name: %s, Age: %d" % (name, age))    # "Name: Alice, Age: 30"
```

#### 2. str.format() (Python 2.6+)

```python
print("Name: {}, Age: {}".format(name, age))
print("Name: {0}, Age: {1}".format(name, age))
print("Name: {name}, Age: {age}".format(name="Alice", age=30))
```

#### 3. f-Strings (Python 3.6+ — PREFERRED)

```python
name = "Alice"
age = 30
salary = 75000.50

# Basic
print(f"Name: {name}, Age: {age}")

# Expressions inside
print(f"Next year: {age + 1}")
print(f"Name upper: {name.upper()}")

# Format specifications
print(f"Salary: ${salary:,.2f}")        # "Salary: $75,000.50"
print(f"Percentage: {0.856:.1%}")       # "Percentage: 85.6%"
print(f"Padded: {42:05d}")              # "Padded: 00042"
print(f"Left: {name:<20}")             # "Left: Alice               "
print(f"Right: {name:>20}")            # "Right:                Alice"
print(f"Center: {name:^20}")           # "Center:        Alice       "

# Debug mode (Python 3.8+)
x = 42
print(f"{x = }")                        # "x = 42"
print(f"{x * 2 = }")                    # "x * 2 = 84"

# Multi-line f-strings
message = (
    f"Name: {name}\n"
    f"Age: {age}\n"
    f"Salary: ${salary:,.2f}"
)

# Nested formatting
width = 20
print(f"{'hello':^{width}}")           # "       hello        "
```

### Format Specification Mini-Language

| Spec | Meaning | Example |
|---|---|---|
| `d` | Integer | `f"{42:05d}"` → `"00042"` |
| `f` | Fixed point | `f"{3.14159:.2f}"` → `"3.14"` |
| `e` | Scientific | `f"{1234567:.2e}"` → `"1.23e+06"` |
| `%` | Percentage | `f"{0.85:.1%}"` → `"85.0%"` |
| `,` | Thousands separator | `f"{1000000:,}"` → `"1,000,000"` |
| `_` | Underscore separator | `f"{1000000:_}"` → `"1_000_000"` |
| `<` | Left align | `f"{'hi':<10}"` → `"hi        "` |
| `>` | Right align | `f"{'hi':>10}"` → `"        hi"` |
| `^` | Center align | `f"{'hi':^10}"` → `"    hi    "` |

---

## 6.6 Text Processing for Data Engineering

### Parsing Structured Text

```python
# Parse log lines
log_line = "2024-01-15 08:30:45 ERROR [worker-3] Connection timeout to db-primary"

timestamp = log_line[:19]                      # "2024-01-15 08:30:45"
level = log_line.split()[2]                    # "ERROR"
component = log_line.split("[")[1].split("]")[0] # "worker-3"
message = log_line.split("] ")[1]              # "Connection timeout to db-primary"
```

### Data Cleaning

```python
def clean_name(name):
    """Clean and normalize a person's name."""
    if not name or not isinstance(name, str):
        return None
    
    # Remove leading/trailing whitespace
    name = name.strip()
    
    # Remove extra internal spaces
    name = " ".join(name.split())
    
    # Title case
    name = name.title()
    
    # Handle special cases
    name = name.replace("Mc ", "Mc")    # McDonald, not Mc Donald
    
    return name

# Examples
clean_name("  john   doe  ")     # "John Doe"
clean_name("JANE SMITH")         # "Jane Smith"
clean_name(None)                 # None
```

### Regular Expressions (Essential for ETL)

```python
import re

# Pattern matching
text = "Order #12345 placed on 2024-01-15 for $99.99"

# Find all numbers
numbers = re.findall(r'\d+', text)           # ['12345', '2024', '01', '15', '99', '99']

# Find date
date = re.search(r'\d{4}-\d{2}-\d{2}', text)
print(date.group())                           # "2024-01-15"

# Find price
price = re.search(r'\$[\d.]+', text)
print(price.group())                          # "$99.99"

# Substitution
cleaned = re.sub(r'[^\w\s]', '', text)       # Remove punctuation

# Compile patterns for reuse (performance)
email_pattern = re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+')
emails = email_pattern.findall(large_text)

# Named groups
pattern = re.compile(
    r'(?P<date>\d{4}-\d{2}-\d{2})\s+'
    r'(?P<time>\d{2}:\d{2}:\d{2})\s+'
    r'(?P<level>\w+)\s+'
    r'(?P<message>.*)'
)
match = pattern.match(log_line)
if match:
    print(match.group('level'))     # "ERROR"
    print(match.groupdict())        # {'date': '...', 'time': '...', ...}
```

### Real ETL Example: Processing CSV Data with String Operations

```python
def clean_csv_record(row):
    """Clean a raw CSV row for loading into a warehouse."""
    return {
        'id': int(row['id'].strip()),
        'name': row['name'].strip().title(),
        'email': row['email'].strip().lower(),
        'phone': re.sub(r'[^\d+]', '', row.get('phone', '')),
        'amount': float(row['amount'].strip().replace(',', '').replace('$', '')),
        'date': row['date'].strip(),
        'status': row.get('status', 'unknown').strip().upper(),
    }

# Processing pipeline
import csv
from datetime import datetime

def process_sales_file(input_path, output_path):
    """Clean and transform sales data."""
    cleaned_records = []
    error_records = []
    
    with open(input_path, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, 1):
            try:
                cleaned = clean_csv_record(row)
                cleaned['processed_at'] = datetime.now().isoformat()
                cleaned_records.append(cleaned)
            except (ValueError, KeyError) as e:
                error_records.append({'row': i, 'error': str(e), 'data': row})
    
    print(f"Processed: {len(cleaned_records)}, Errors: {len(error_records)}")
    return cleaned_records, error_records
```

---

## Common Mistakes

### Mistake 1: String Concatenation in Loops

```python
# ❌ O(n²) — creates new string every iteration
result = ""
for word in ten_thousand_words:
    result += word + " "

# ✅ O(n) — single join
result = " ".join(ten_thousand_words)
```

### Mistake 2: Not Specifying Encoding

```python
# ❌ May crash on non-UTF-8 files
with open('data.csv') as f:
    data = f.read()

# ✅ Always specify encoding
with open('data.csv', encoding='utf-8', errors='replace') as f:
    data = f.read()
```

### Mistake 3: Confusing `str` Length and `bytes` Length

```python
text = "café"
print(len(text))                        # 4 (characters)
print(len(text.encode('utf-8')))        # 5 (bytes — é is 2 bytes)
```

---

## Worked Example: Clean a Raw Name Field

### Input

```python
raw = "  john   DOE  "
```

### Code

```python
def clean_name(name):
    if not name or not isinstance(name, str):
        return None
    return " ".join(name.split()).title()

clean_name(raw)   # "John Doe"
```

### Execution Trace

```
not name → False (non-empty after strip would matter; "  " is truthy!)
isinstance → True
name.split() → ["john", "DOE"]  (any whitespace runs)
" ".join(...) → "john DOE"
.title() → "John Doe"
```

---

## Key Takeaways

| Concept | Key Takeaway |
|---|---|
| **Unicode** | Universal character standard; Python 3 strings are Unicode |
| **UTF-8** | Variable-width encoding (1-4 bytes per character) |
| **Immutability** | Strings can't be modified; operations create new strings |
| **f-Strings** | Preferred formatting method (fast, readable) |
| **join()** | O(n) string building vs O(n²) for concatenation in loops |
| **Regex** | Essential for ETL text processing and parsing |
| **Encoding** | Always specify encoding when reading/writing files |

---

## Practice Problems

1. Encode `"NexusMart 🐍"` to UTF-8; print byte length vs character length.  
2. Build `"col1 | col2 | col3"` from a list with `join`.  
3. Parse `"ERROR 2026-01-15 Connection failed"` with `re` for level and date.  
4. Format `revenue = 1809.96` as `"$1,809.96"` with an f-string spec.  
5. Refactor a loop that does `s += chunk` to use a list + `join`.  

---

## Interview Questions

**Beginner:** Unicode vs UTF-8? — Unicode is characters/code points; UTF-8 is byte encoding.  

**Intermediate:** Why `join` in a loop instead of `+=`? — `+=` creates new strings repeatedly → O(n²).  

**Advanced:** When use `errors='replace'` on decode? — Unknown bytes in legacy files; log quarantine rows.  

---

## Professional Notes

- Always **`encoding='utf-8'`** on `open()` unless you detected otherwise (**chardet**).  
- Normalize emails with **`.strip().lower()`** at ingest.  
- Compile regex once with **`re.compile`** for high-volume logs.  

---

## What's Next

**Part 7: Collections and Data Structures** — lists, dicts, sets (continue at [START_HERE.md](START_HERE.md)).

---

## Revision Checklist

- [ ] Can you explain the difference between Unicode, UTF-8, and ASCII?
- [ ] Can you encode/decode strings with proper error handling?
- [ ] Can you explain why string concatenation in loops is O(n²)?
- [ ] Can you use f-strings with format specifications (alignment, precision)?
- [ ] Can you use `split()`, `join()`, `strip()`, `replace()` fluently?
- [ ] Can you write regex patterns to extract data from text?
- [ ] Can you implement a data cleaning function for ETL pipelines?
- [ ] Can you explain string immutability and its implications?
- [ ] Can you handle encoding issues in data files?
- [ ] Can you use `re.compile()` for performance with repeated patterns?

---

*Previous: [Part 5 — Operators](part_05_operators.md) | Next: [Part 7 — Collections and Data Structures](part_07_collections_data_structures.md)*
