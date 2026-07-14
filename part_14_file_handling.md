# Part 14: File Handling

> **After Part 13** you handle failures. Pipelines read and write **files** — CSV exports, JSON APIs, NDJSON logs. Here you do I/O safely with context managers and encoding.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Strings, bytes, UTF-8 | 4, 6 |
| Exceptions | 13 |
| Generators for large data | 12 |

---

## Learning Objectives

1. Use `with open(...)` and explain why it matters  
2. Read/write **CSV**, **JSON**, **NDJSON** with explicit encoding  
3. Process **large files** line-by-line without loading RAM  
4. Understand text (`'r'`) vs binary (`'rb'`) modes  
5. Export NexusMart reports to CSV and JSON  

---

## 14.1 Reading and Writing Files

### The `open()` Function

#### Formal Definition

**`open()`** returns a **file object** — a wrapper around an OS file descriptor that Python uses for buffered text or binary I/O. The file object is iterable (line-by-line in text mode).

| Mode | Meaning | Creates file? | Truncates? |
|------|---------|---------------|------------|
| `'r'` | Read | No | No |
| `'w'` | Write | Yes | **Yes** |
| `'a'` | Append | Yes | No |
| `'x'` | Exclusive create | Yes | N/A |
| `'rb'` / `'wb'` | Binary read/write | Varies | Varies |

> ⚠ **Wrong:** "I can omit `encoding` on Linux — it always works."  
> ✅ **Correct:** "Always pass `encoding='utf-8'` for text files in pipelines unless you have detected another encoding (**Part 6**)."

```python
# Syntax: open(file, mode='r', encoding=None, ...)

# Common modes
# 'r'  — Read (default). Error if file doesn't exist.
# 'w'  — Write. Creates file or TRUNCATES existing file.
# 'a'  — Append. Creates file or appends to existing.
# 'x'  — Exclusive create. Error if file already exists.
# 'b'  — Binary mode. Combine: 'rb', 'wb'.
# 't'  — Text mode (default). Combine: 'rt', 'wt'.
# '+'  — Read and write. Combine: 'r+', 'w+'.
```

### Context Managers (`with` Statement)

#### Formal Definition

A **context manager** is an object that defines **`__enter__()`** and **`__exit__()`** so Python can run setup/cleanup around a block. For files, `__exit__` closes the file even when an exception occurs.

```python
# ✅ ALWAYS use 'with' — guarantees file is closed
with open('data.txt', 'r', encoding='utf-8') as f:
    content = f.read()
# f is automatically closed here, even if an exception occurred

# ❌ NEVER do this in production
f = open('data.txt')
content = f.read()
f.close()              # May never execute if exception occurs between open and close
```

### Reading Methods

```python
# Read entire file as string
with open('data.txt', encoding='utf-8') as f:
    content = f.read()                    # Entire file as one string

# Read all lines as list
with open('data.txt', encoding='utf-8') as f:
    lines = f.readlines()                 # List of strings (includes \n)

# Read line by line (memory efficient — best for large files)
with open('data.txt', encoding='utf-8') as f:
    for line in f:                        # File object is an iterator
        process(line.strip())

# Read specific number of characters
with open('data.txt', encoding='utf-8') as f:
    chunk = f.read(1024)                  # Read 1024 characters
```

### Writing Methods

```python
# Write string
with open('output.txt', 'w', encoding='utf-8') as f:
    f.write("Hello, World!\n")
    f.write("Second line\n")

# Write multiple lines
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open('output.txt', 'w', encoding='utf-8') as f:
    f.writelines(lines)                   # Does NOT add newlines automatically

# Append to file
with open('log.txt', 'a', encoding='utf-8') as f:
    f.write(f"[{datetime.now()}] Event occurred\n")
```

---

## 14.2 CSV Files

### Formal Definition (CSV)

**CSV** (Comma-Separated Values) is a text format where each line is a row and fields are separated by a delimiter (usually `,`). The `csv` module handles quoting, embedded commas, and newlines inside fields per RFC-style rules.

| Reader | Returns per row | Best for |
|--------|-----------------|----------|
| `csv.reader` | `list` of strings | Positional columns |
| `csv.DictReader` | `dict` keyed by header | Named columns (ETL default) |

### Reading CSV

```python
import csv

# Basic CSV reading
with open('data.csv', encoding='utf-8') as f:
    reader = csv.reader(f)
    header = next(reader)             # First row = headers
    for row in reader:
        print(row)                    # List of strings: ['Alice', '30', 'NYC']

# DictReader — rows as dictionaries (PREFERRED)
with open('data.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for record in reader:
        print(record)                 # {'name': 'Alice', 'age': '30', 'city': 'NYC'}
        # Note: ALL values are STRINGS — you must convert manually
        age = int(record['age'])
```

### Writing CSV

```python
import csv

# Writing with csv.writer
headers = ['name', 'age', 'city']
rows = [
    ['Alice', 30, 'NYC'],
    ['Bob', 25, 'London'],
]

with open('output.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(rows)

# Writing with DictWriter
records = [
    {'name': 'Alice', 'age': 30, 'city': 'NYC'},
    {'name': 'Bob', 'age': 25, 'city': 'London'},
]

with open('output.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['name', 'age', 'city'])
    writer.writeheader()
    writer.writerows(records)
```

---

## 14.3 JSON Files

### Reading JSON

```python
import json

# Read entire JSON file
with open('data.json', encoding='utf-8') as f:
    data = json.load(f)                   # Parse file → Python object

# Parse JSON string
json_string = '{"name": "Alice", "age": 30}'
data = json.loads(json_string)            # Parse string → Python object
```

### Writing JSON

```python
import json

data = {"name": "Alice", "scores": [95, 87, 92], "active": True}

# Write to file
with open('output.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Convert to string
json_string = json.dumps(data, indent=2, ensure_ascii=False)
```

### JSON ↔ Python Type Mapping

| JSON | Python |
|---|---|
| `object` `{}` | `dict` |
| `array` `[]` | `list` |
| `string` | `str` |
| `number` (int) | `int` |
| `number` (float) | `float` |
| `true`/`false` | `True`/`False` |
| `null` | `None` |

### Custom JSON Serialization

```python
import json
from datetime import datetime, date
from decimal import Decimal

class CustomEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        if isinstance(obj, Decimal):
            return float(obj)
        if isinstance(obj, set):
            return list(obj)
        return super().default(obj)

data = {
    "timestamp": datetime.now(),
    "amount": Decimal("99.99"),
    "tags": {"python", "data"},
}

json_str = json.dumps(data, cls=CustomEncoder, indent=2)
```

---

## 14.4 NDJSON (Newline-Delimited JSON)

### Formal Definition

**NDJSON** (also called JSON Lines or `.jsonl`) stores one JSON object per line. This format is ideal for streaming and large datasets because you can process one record at a time.

```python
# Reading NDJSON (streaming — memory efficient)
def read_ndjson(filepath):
    with open(filepath, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:                      # Skip empty lines
                yield json.loads(line)

# Usage
for record in read_ndjson('data.jsonl'):
    process(record)

# Writing NDJSON
def write_ndjson(records, filepath):
    with open(filepath, 'w', encoding='utf-8') as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + '\n')
```

### Why NDJSON for Data Engineering

| Feature | Regular JSON | NDJSON |
|---|---|---|
| Structure | Single array/object | One object per line |
| Streaming | Must load entire file | Process line by line |
| Memory | O(n) — entire file | O(1) — one record |
| Append | Must rewrite file | Just append a line |
| Partial failures | File is invalid | Only bad lines affected |
| Tools | Standard JSON parsers | `jq`, streaming parsers |

---

## 14.5 Large File Processing

### Processing Files Larger Than RAM

```python
# Pattern 1: Line-by-line processing
def count_errors(log_path):
    error_count = 0
    with open(log_path, encoding='utf-8') as f:
        for line in f:                    # Iterator — one line at a time
            if 'ERROR' in line:
                error_count += 1
    return error_count

# Pattern 2: Chunk-based processing (binary files)
def process_large_binary(filepath, chunk_size=8192):
    with open(filepath, 'rb') as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            process_chunk(chunk)

# Pattern 3: Generator pipeline for large CSVs
def etl_pipeline(input_path, output_path, batch_size=10000):
    import csv
    
    def read_records():
        with open(input_path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for record in reader:
                yield record
    
    def transform(records):
        for r in records:
            yield {
                'id': int(r['id']),
                'name': r['name'].strip().title(),
                'amount': round(float(r['amount']), 2),
            }
    
    records = read_records()
    transformed = transform(records)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for record in transformed:
            f.write(json.dumps(record) + '\n')
```

---

## 14.6 Context Managers

### Formal Definition

A **context manager** is an object that defines the `__enter__()` and `__exit__()` methods, allowing it to be used with the `with` statement for automatic resource management.

```python
# How 'with' works internally
# with open('file.txt') as f:
#     data = f.read()

# Is equivalent to:
manager = open('file.txt')
f = manager.__enter__()
try:
    data = f.read()
finally:
    manager.__exit__(None, None, None)    # Always called — closes file
```

### Building Custom Context Managers

```python
# Method 1: Class-based
class DatabaseConnection:
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.conn = None
    
    def __enter__(self):
        self.conn = connect(self.connection_string)
        return self.conn
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.conn:
            if exc_type:
                self.conn.rollback()
            else:
                self.conn.commit()
            self.conn.close()
        return False          # Don't suppress exceptions

# Usage
with DatabaseConnection("postgresql://...") as conn:
    conn.execute("INSERT INTO users VALUES (%s, %s)", ("Alice", 30))
# Auto-committed and closed

# Method 2: Using contextlib (simpler)
from contextlib import contextmanager

@contextmanager
def timer(label):
    import time
    start = time.perf_counter()
    try:
        yield                 # Control passes to 'with' body
    finally:
        elapsed = time.perf_counter() - start
        print(f"{label}: {elapsed:.4f}s")

with timer("Data processing"):
    process_large_dataset()
# Output: "Data processing: 3.2451s"
```

---

## Summary

| Concept | Key Takeaway |
|---|---|
| **open()** | Always use `with`, always specify `encoding='utf-8'` |
| **CSV** | Use `DictReader`/`DictWriter`; values are always strings |
| **JSON** | `load()`/`dump()` for files; `loads()`/`dumps()` for strings |
| **NDJSON** | One JSON per line; ideal for streaming and large datasets |
| **Large files** | Process line by line (iterator); never `read()` entire file |
| **Context managers** | Automatic resource cleanup with `with` statement |

## Practice Problems

1. Write NexusMart `ORDERS` to `orders.json` with `ensure_ascii=False`.  
2. Read a 1GB NDJSON file with a generator — never `.read()`.  
3. Export completed orders to CSV with `DictWriter`.  
4. Fix `open("file.csv")` without encoding on Windows.  

---

## What's Next

**Part 15: Modules and Packages** — structure reusable pipeline code.

---

## Revision Checklist

- [ ] Can you read/write text, CSV, JSON, and NDJSON files?
- [ ] Can you process files larger than RAM using iterators?
- [ ] Can you explain why `with` is important for file handling?
- [ ] Can you create a custom JSON encoder for datetime and Decimal?
- [ ] Can you explain NDJSON advantages over regular JSON for data pipelines?
- [ ] Can you build a custom context manager (class-based and decorator-based)?
- [ ] Can you handle encoding errors when reading files?

---

*Previous: [Part 13 — Exception Handling](part_13_exception_handling.md) | Next: [Part 15 — Modules and Packages](part_15_modules_packages.md)*
