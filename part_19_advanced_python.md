# Part 19: Advanced Python

> **After Part 18** you know cost of operations. This chapter surveys **stdlib power tools** — itertools, collections, pathlib, datetime, typing, and concurrency basics — used daily in DE codebases.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Iterators, comprehensions | 11–12 |
| Modules | 15 |
| OOP basics | 16 |

---

## Learning Objectives

1. Use **`itertools`** for combinatorics and grouping  
2. Apply **`collections`** beyond dict/list  
3. Handle paths with **`pathlib`**  
4. Work with **timezones** via `datetime`  
5. Read **type hints** and optional `mypy` checks  

---

## 19.1 Context Managers (Deep Dive)

### The Protocol

```python
from contextlib import contextmanager
import time

# Class-based context manager
class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.4f}s")
        return False    # Don't suppress exceptions

# Decorator-based (simpler)
@contextmanager
def managed_resource(name):
    print(f"Acquiring {name}")
    resource = acquire(name)
    try:
        yield resource          # Body of 'with' block executes here
    except Exception as e:
        print(f"Error with {name}: {e}")
        raise
    finally:
        print(f"Releasing {name}")
        resource.release()
```

### Multiple Context Managers

```python
# Python 3.10+ parenthesized form
with (
    open('input.csv') as infile,
    open('output.csv', 'w') as outfile,
    Timer() as timer,
):
    for line in infile:
        outfile.write(transform(line))
```

---

## 19.2 `itertools` — Iterator Building Blocks

### Most Useful Functions

```python
from itertools import (
    chain, islice, groupby, product, combinations, count, 
    cycle, repeat, accumulate, zip_longest, takewhile, dropwhile
)

# chain — concatenate iterables
combined = chain([1, 2], [3, 4], [5])      # 1, 2, 3, 4, 5
all_records = chain.from_iterable(batches)  # Flatten batches

# islice — slice any iterator
first_ten = list(islice(infinite_stream, 10))
# Works on generators, files, any iterator — unlike regular slicing

# groupby — group consecutive elements (MUST be pre-sorted!)
from itertools import groupby

data = [
    {"dept": "eng", "name": "Alice"},
    {"dept": "eng", "name": "Bob"},
    {"dept": "sales", "name": "Charlie"},
    {"dept": "sales", "name": "Diana"},
]
# Data MUST be sorted by group key first!
for dept, members in groupby(data, key=lambda x: x['dept']):
    print(f"{dept}: {list(members)}")

# product — Cartesian product
for x, y in product([1, 2], ['a', 'b']):
    print(x, y)    # (1,'a'), (1,'b'), (2,'a'), (2,'b')

# combinations
list(combinations([1, 2, 3], 2))    # [(1,2), (1,3), (2,3)]

# accumulate — running totals
list(accumulate([1, 2, 3, 4]))      # [1, 3, 6, 10]

# takewhile / dropwhile
list(takewhile(lambda x: x < 5, [1, 3, 5, 2, 1]))  # [1, 3]
list(dropwhile(lambda x: x < 5, [1, 3, 5, 2, 1]))  # [5, 2, 1]

# zip_longest — zip without truncation
list(zip_longest([1, 2, 3], ['a', 'b'], fillvalue='?'))
# [(1, 'a'), (2, 'b'), (3, '?')]

# count — infinite counter
for i in islice(count(start=10, step=5), 5):
    print(i)    # 10, 15, 20, 25, 30

# batched (Python 3.12+)
from itertools import batched
list(batched(range(10), 3))    # [(0,1,2), (3,4,5), (6,7,8), (9,)]
```

---

## 19.3 `collections` Module

```python
from collections import (
    defaultdict, Counter, deque, namedtuple, OrderedDict, ChainMap
)

# defaultdict — dict with automatic defaults
word_index = defaultdict(list)
for i, word in enumerate(words):
    word_index[word].append(i)

# Counter — count hashable objects
from collections import Counter
counts = Counter("abracadabra")
# Counter({'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1})
counts.most_common(3)              # [('a', 5), ('b', 2), ('r', 2)]

# deque — double-ended queue with O(1) operations at both ends
from collections import deque
dq = deque(maxlen=5)               # Fixed-size buffer
dq.append(1)                       # Add right
dq.appendleft(0)                   # Add left: O(1)!
dq.popleft()                       # Remove left: O(1)!

# ChainMap — search multiple dicts as one
from collections import ChainMap
defaults = {"color": "blue", "size": "medium"}
user_prefs = {"color": "red"}
config = ChainMap(user_prefs, defaults)
print(config["color"])             # "red" (user_prefs checked first)
print(config["size"])              # "medium" (falls through to defaults)
```

---

## 19.4 `functools` Module

```python
from functools import lru_cache, partial, wraps, reduce, cached_property

# lru_cache — memoization
@lru_cache(maxsize=256)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

fibonacci(100)                     # Instant — without cache would be impossibly slow
fibonacci.cache_info()             # CacheInfo(hits=98, misses=101, maxsize=256, currsize=101)

# partial — pre-fill function arguments
from functools import partial
import json

pretty_json = partial(json.dumps, indent=2, ensure_ascii=False)
print(pretty_json({"name": "Alice"}))

# cached_property — computed once, then cached (Python 3.8+)
from functools import cached_property

class DataSet:
    def __init__(self, data):
        self._data = data
    
    @cached_property
    def statistics(self):
        """Expensive computation, cached after first access."""
        return {
            'count': len(self._data),
            'sum': sum(self._data),
            'mean': sum(self._data) / len(self._data),
        }
```

---

## 19.5 `pathlib` — Modern Path Handling

```python
from pathlib import Path

# Creating paths
p = Path("/data/pipeline/output")
p = Path.home() / "projects" / "etl"    # / operator for joining!
p = Path.cwd() / "data"

# Path operations
p = Path("/data/pipeline/output/sales_2024.csv")
print(p.name)           # "sales_2024.csv"
print(p.stem)           # "sales_2024"
print(p.suffix)         # ".csv"
print(p.parent)         # Path("/data/pipeline/output")
print(p.parts)          # ('/', 'data', 'pipeline', 'output', 'sales_2024.csv')

# File operations
p.exists()              # True/False
p.is_file()             # True/False
p.is_dir()              # True/False

# Read/Write (convenience methods)
text = p.read_text(encoding='utf-8')
p.write_text("content", encoding='utf-8')
data = p.read_bytes()

# Directory operations
p.mkdir(parents=True, exist_ok=True)     # Create nested dirs

# Glob — find files matching pattern
for csv_file in Path("/data").glob("**/*.csv"):     # Recursive
    print(csv_file)

for json_file in Path("/data").rglob("*.json"):     # Same as glob("**/*.json")
    process(json_file)
```

---

## 19.6 `datetime` Module

```python
from datetime import datetime, date, time, timedelta, timezone

# Current time
now = datetime.now()                        # Local time
utc_now = datetime.now(timezone.utc)        # UTC time

# Creating datetime
dt = datetime(2024, 1, 15, 8, 30, 0)       # 2024-01-15 08:30:00

# Parsing strings
dt = datetime.strptime("2024-01-15", "%Y-%m-%d")
dt = datetime.fromisoformat("2024-01-15T08:30:00+05:30")

# Formatting
dt.strftime("%Y-%m-%d %H:%M:%S")           # "2024-01-15 08:30:00"
dt.isoformat()                              # "2024-01-15T08:30:00"

# Arithmetic
tomorrow = now + timedelta(days=1)
last_week = now - timedelta(weeks=1)
duration = datetime(2024, 12, 31) - datetime(2024, 1, 1)
print(duration.days)                         # 365

# Timestamps
timestamp = dt.timestamp()                   # Unix timestamp (float)
dt = datetime.fromtimestamp(timestamp)        # Back to datetime
```

---

## 19.7 `typing` Module — Type Hints

```python
from typing import (
    Any, Callable, Iterator, Generator, TypeVar, Protocol
)
# Note: For Python 3.9+, use built-in collections (list, dict, set, tuple) instead of typing.List/Dict
# For Python 3.10+, use X | Y instead of typing.Union[X, Y] and X | None instead of typing.Optional[X]

# Basic type hints
def process(name: str, age: int) -> dict:
    return {"name": name, "age": age}

# Collections (Python 3.9+: use built-in types)
def get_users() -> list[dict[str, str]]:
    return [{"name": "Alice"}, {"name": "Bob"}]

# Optional — can be None (Python 3.10+ syntax)
def find_user(id: int) -> dict | None:
    return users.get(id)    # Returns dict or None

# Union — multiple types
def process(value: int | str) -> str:    # Python 3.10+ syntax
    return str(value)

# Callable — function types
def apply(func: Callable[[int], int], data: list[int]) -> list[int]:
    return [func(x) for x in data]

# TypeVar — generic types
T = TypeVar('T')
def first(items: list[T]) -> T:
    return items[0]

# Protocol — structural typing (duck typing with type hints)
from typing import Protocol

class Readable(Protocol):
    def read(self) -> str: ...

def process_input(source: Readable) -> str:
    return source.read()    # Works with any object that has .read()
```

---

## 19.8 Concurrency Fundamentals

### Threading (I/O-bound tasks)

```python
import threading
import concurrent.futures

# Thread pool for I/O-bound tasks
def fetch_url(url):
    response = requests.get(url)
    return response.json()

urls = ["https://api.example.com/1", "https://api.example.com/2"]

with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
    results = list(executor.map(fetch_url, urls))
```

### Multiprocessing (CPU-bound tasks)

```python
import concurrent.futures

def process_chunk(chunk):
    """CPU-intensive processing."""
    return [transform(record) for record in chunk]

chunks = [records[i:i+1000] for i in range(0, len(records), 1000)]

with concurrent.futures.ProcessPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(process_chunk, chunks))
    flat_results = [item for sublist in results for item in sublist]
```

### When to Use What

| Task Type | Solution | Why |
|---|---|---|
| **I/O-bound** (API calls, file reads, DB queries) | `threading` / `asyncio` | GIL released during I/O waits |
| **CPU-bound** (data transformation, computation) | `multiprocessing` | Separate processes bypass GIL |
| **Mixed** | Combination | Threading for I/O, multiprocessing for CPU |

---

## Summary

| Module | Key Purpose |
|---|---|
| **itertools** | Chain, slice, group, combine iterators efficiently |
| **collections** | defaultdict, Counter, deque, namedtuple |
| **functools** | lru_cache, partial, wraps, reduce |
| **pathlib** | Modern file path handling with `/` operator |
| **datetime** | Date/time creation, parsing, formatting, arithmetic |
| **typing** | Type hints for documentation and static analysis |
| **concurrent.futures** | Simple API for threading and multiprocessing |

## Practice Problems

1. `pathlib.Path("data").glob("*.csv")` list files.  
2. Parse UTC timestamp with `datetime.fromisoformat`.  
3. Type-hint `def revenue(orders: list[dict]) -> float`.  

---

## What's Next

**Part 20: Data Engineering Python** — capstone ETL on NexusMart.

---

## Revision Checklist

- [ ] Can you use `itertools.chain`, `islice`, `groupby`?
- [ ] Can you use `defaultdict`, `Counter`, `deque`?
- [ ] Can you use `lru_cache` and `partial`?
- [ ] Can you use `pathlib.Path` for file operations?
- [ ] Can you parse, format, and do arithmetic with `datetime`?
- [ ] Can you write type hints with `Optional`, `Union`, `Callable`?
- [ ] Can you choose between threading and multiprocessing?
- [ ] Can you build a context manager with `@contextmanager`?

---

*Previous: [Part 18 — Python Memory and Performance](part_18_memory_performance.md) | Next: [Part 20 — Data Engineering Python](part_20_data_engineering_python.md)*
