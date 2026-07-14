# Part 15: Modules and Packages

> **After Part 14** your scripts grow. **Modules** organize code; **packages** scale projects; **venv** isolates dependencies — required before Airflow DAGs and shared pipeline libraries.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Functions, imports used informally | 1–10 |
| File paths (strings) | 6, 14 |

---

## Learning Objectives

1. Explain **import** resolution and `__name__ == "__main__"`  
2. Create packages with `__init__.py` / namespace packages  
3. Use **venv** and `pip` / `pyproject.toml`  
4. Avoid circular imports and heavy module-level side effects  
5. Package `nexusmart` as importable project code  

---

## 15.1 Imports

### How Imports Work

When you write `import module`, Python:

1. **Checks `sys.modules`** — if already imported, returns cached version
2. **Finds the module** — searches `sys.path` (list of directories)
3. **Compiles to bytecode** — creates `.pyc` in `__pycache__/`
4. **Executes the module** — runs all top-level code
5. **Creates module object** — binds it to the name in current namespace

### Import Styles

```python
# 1. Import entire module
import os
os.path.exists("/tmp")

# 2. Import specific names
from os.path import exists, join
exists("/tmp")

# 3. Import with alias
import pandas as pd
import numpy as np
from datetime import datetime as dt

# 4. Import all (AVOID in production)
from os.path import *          # Pollutes namespace — hard to track origins

# 5. Conditional import
try:
    import ujson as json        # Fast JSON library
except ImportError:
    import json                 # Fallback to standard library

# 6. Lazy import (inside function)
def process_data():
    import pandas as pd         # Only imported when function is called
    return pd.DataFrame(data)
```

### Import Best Practices

```python
# ✅ Standard import ordering (PEP 8)
# 1. Standard library
import os
import sys
import json
from datetime import datetime
from pathlib import Path

# 2. Third-party libraries (blank line separator)
import pandas as pd
import requests
from sqlalchemy import create_engine

# 3. Local application imports (blank line separator)
from mypackage.utils import clean_data
from mypackage.config import DATABASE_URL
```

---

## 15.2 Standard Library Highlights

| Module | Purpose | Key Functions |
|---|---|---|
| `os` | OS interface | `os.environ`, `os.listdir()`, `os.makedirs()` |
| `sys` | System parameters | `sys.argv`, `sys.path`, `sys.exit()` |
| `pathlib` | Modern path handling | `Path.exists()`, `Path.glob()`, `Path.read_text()` |
| `json` | JSON encoding/decoding | `json.load()`, `json.dumps()` |
| `csv` | CSV reading/writing | `csv.DictReader()`, `csv.DictWriter()` |
| `datetime` | Date and time | `datetime.now()`, `timedelta()` |
| `collections` | Specialized containers | `defaultdict`, `Counter`, `deque`, `namedtuple` |
| `itertools` | Iterator utilities | `chain()`, `islice()`, `groupby()` |
| `functools` | Function utilities | `wraps()`, `lru_cache()`, `reduce()` |
| `logging` | Logging framework | `logging.info()`, `logging.error()` |
| `re` | Regular expressions | `re.match()`, `re.findall()`, `re.sub()` |
| `typing` | Type hints | `List`, `Dict`, `Optional`, `Union` |
| `unittest` | Testing framework | `TestCase`, `assertEqual()` |
| `hashlib` | Secure hashing | `hashlib.sha256()`, `hashlib.md5()` |
| `gzip` | Gzip compression | `gzip.open()` |
| `sqlite3` | SQLite database | `sqlite3.connect()` |

---

## 15.3 Custom Modules

```python
# utils.py — your custom module
"""Utility functions for data processing."""

def clean_name(name):
    """Clean and normalize a name."""
    if not name:
        return None
    return name.strip().title()

def safe_float(value, default=0.0):
    """Safely convert to float."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return default

# Module-level constant
DEFAULT_ENCODING = 'utf-8'
```

```python
# main.py — using the module
from utils import clean_name, safe_float, DEFAULT_ENCODING

name = clean_name("  john doe  ")     # "John Doe"
amount = safe_float("invalid")         # 0.0
```

### `if __name__ == "__main__"` Guard

```python
# utils.py
def process():
    print("Processing...")

# Code below only runs when executed directly, NOT when imported
if __name__ == "__main__":
    print("Running as main script")
    process()
else:
    # When imported: __name__ == "utils"
    pass
```

---

## 15.4 Package Structure

### What is a Package?

A **package** is a directory containing Python modules and an `__init__.py` file. Packages allow hierarchical organization of modules.

```
my_pipeline/
├── __init__.py              # Makes this a package
├── config.py                # Configuration
├── extractors/
│   ├── __init__.py
│   ├── api.py               # API extraction
│   ├── database.py          # Database extraction
│   └── file.py              # File extraction
├── transformers/
│   ├── __init__.py
│   ├── clean.py             # Data cleaning
│   └── enrich.py            # Data enrichment
├── loaders/
│   ├── __init__.py
│   ├── warehouse.py         # Warehouse loading
│   └── lake.py              # Data lake loading
└── utils/
    ├── __init__.py
    ├── logging.py
    └── validation.py
```

### `__init__.py`

```python
# my_pipeline/__init__.py
"""Data pipeline package."""
__version__ = "1.0.0"

# Re-export commonly used items for convenience
from .config import Config
from .extractors.api import APIExtractor
from .transformers.clean import clean_data
```

```python
# Usage after __init__.py setup
from my_pipeline import Config, APIExtractor, clean_data
# Instead of:
from my_pipeline.config import Config
from my_pipeline.extractors.api import APIExtractor
```

---

## 15.5 Virtual Environments

### Why Virtual Environments

Without virtual environments, all projects share the same Python packages — creating dependency conflicts. Virtual environments give each project its own isolated set of dependencies.

### Creating and Using

```bash
# Create virtual environment
python -m venv .venv

# Activate (Linux/Mac)
source .venv/bin/activate

# Activate (Windows)
.venv\Scripts\activate

# Install packages (into the virtual environment)
pip install pandas requests sqlalchemy

# Deactivate
deactivate
```

---

## 15.6 Dependency Management

### `requirements.txt`

```txt
# requirements.txt
pandas==2.2.0
requests>=2.31.0,<3.0.0
sqlalchemy~=2.0
python-dateutil
```

```bash
# Install all dependencies
pip install -r requirements.txt

# Generate from current environment
pip freeze > requirements.txt
```

### `pyproject.toml` (Modern Standard)

```toml
# pyproject.toml (PEP 621)
[project]
name = "my-pipeline"
version = "1.0.0"
requires-python = ">=3.10"
dependencies = [
    "pandas>=2.0",
    "requests>=2.31",
    "sqlalchemy>=2.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0",
    "ruff>=0.1",
    "mypy>=1.0",
]
```

---

## Summary

| Concept | Key Takeaway |
|---|---|
| **Imports** | Modules are cached in `sys.modules`; follow PEP 8 ordering |
| **Standard Library** | Rich built-in modules — know `os`, `pathlib`, `json`, `csv`, `datetime`, `collections` |
| **Custom Modules** | Any `.py` file is a module; use `__name__ == "__main__"` guard |
| **Packages** | Directories with `__init__.py`; organize code hierarchically |
| **Virtual Environments** | Isolate project dependencies with `venv` |
| **Dependencies** | Use `pyproject.toml` (modern) or `requirements.txt` |

## Practice Problems

1. Split NexusMart helpers into `nexusmart/` package with `__init__.py` exporting `ORDERS`.  
2. Add `if __name__ == "__main__":` CLI printing order count.  
3. Create `requirements.txt` with pinned `pytest` for a fake project.  

---

## What's Next

**Part 16: OOP** — classes for pipeline components.

---

## Revision Checklist

- [ ] Can you explain what happens when Python executes `import module`?
- [ ] Can you organize imports according to PEP 8?
- [ ] Can you create a properly structured Python package?
- [ ] Can you explain `__init__.py` and `__name__`?
- [ ] Can you create and use virtual environments?
- [ ] Can you manage dependencies with `requirements.txt` and `pyproject.toml`?

---

*Previous: [Part 14 — File Handling](part_14_file_handling.md) | Next: [Part 16 — Object-Oriented Programming](part_16_oop.md)*
