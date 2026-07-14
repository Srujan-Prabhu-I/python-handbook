
<div style="display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; height:100vh; padding:40px 30px; box-sizing:border-box;">
<h1 style="font-size:44px; font-weight:900; color:#1e40af; border:none; page-break-before:auto; margin:0; letter-spacing:-0.5px; line-height:1.1;">The Python Mechanics Handbook</h1>
<p style="font-size:20px; font-weight:600; color:#334155; margin-top:28px; line-height:1.4;">A Deep-Dive into Memory, Internals, and Architecture</p>
<p style="font-size:14px; color:#64748b; margin-top:16px; font-style:italic; line-height:1.5;">From programming basics to production-ready Python<br/>with data engineering depth.</p>
<div style="margin-top:36px; padding:12px 36px; border:2px solid #3b82f6; border-radius:8px; background:#eff6ff;">
<p style="font-size:12px; font-weight:600; color:#1e40af; margin:0; letter-spacing:0.5px;">26 Chapters · Python 3.12+ · Internals-First Approach</p>
</div>
</div>

## Table of Contents

| # | Chapter |
|---|--------|
| 0 | Before Python — Your Learning Environment |
| 1 | Introduction to Python |
| 2 | How Python Works Internally |
| 3 | Variables, Objects, and References |
| 4 | Python Data Types |
| 5 | Operators |
| 6 | Strings Deep Dive |
| 7 | Collections and Data Structures |
| 8 | Control Flow |
| 9 | Loops and Iteration |
| 10 | Functions |
| 11 | Comprehensions |
| 12 | Iterables, Iterators, and Generators |
| 13 | Exception Handling |
| 14 | File Handling |
| 15 | Modules and Packages |
| 16 | Object-Oriented Programming |
| 17 | Functional Python |
| 18 | Python Memory and Performance |
| 19 | Advanced Python |
| 20 | Data Engineering Python |
| 21 | Python Before Pandas |
| 22 | Python Before Airflow |
| 23 | Python Before Spark |
| 24 | Common Python Mistakes |
| 25 | Final Master Revision |
| 26 | Python Practical Toolkit & Collection Mastery |
| — | Practice Solutions |

<div style="page-break-after:always;"></div>



# Part 0: Before Python — Your Learning Environment

> **Chapter 0.** Parts 1–25 share the same study pattern: prerequisites → objectives → content → practice → interview → what's next.

> **Who is this for?** This handbook assumes you know basic programming concepts but want to master how Python *actually* works under the hood. You'll need a text editor (like VS Code) and Python 3.12+ installed on your system.

---

## Why This Handbook Exists

### The Problem: Learning Python Without Foundations

Many tutorials teach syntax in isolation:

```python
x = 10
print(x)
```

You can copy that — but you still do not know **what `x` is in memory**, why `b = a` does not copy a list, or why `0.1 + 0.2` is not exactly `0.3`. Those gaps hurt you in interviews and in data pipelines.

### The Solution: Mental Models First

This handbook uses a structured, mechanism-first approach:

| Layer | What you learn |
|-------|----------------|
| **Concept** | Formal definition + wrong vs correct mental model |
| **Mechanism** | How CPython actually behaves |
| **Worked example** | Input → code → execution trace → output |
| **Practice** | Problems you solve in a script |
| **Data engineering** | How the idea appears in ETL, Airflow, Spark |

---

## How to Study This Handbook

1. Read parts **in order**: **0 → 1 → 2 → … → 25**.  
2. **Type every example** — do not only read. Change values and break things on purpose.  
3. Complete **Practice Problems** at the end of each part before moving on.  
4. Use **Part 25** for interview drills and the 30-day plan.  
5. Build the **Part 20** pipeline project before starting Pandas (Part 21 preview).

**Do not skip Part 3** before heavy work with lists and dicts — the reference model is the foundation for everything else.

---

## NexusMart — One Dataset for All Examples

All hands-on examples from **Part 7 onward** use the same fictional online store, **NexusMart**. 

*(Note for LinkedIn readers: You can find the full `nexusmart.py` dataset file linked in the post or GitHub repository associated with this handbook).*

Here is a quick look at the data structure you will be working with:

```python
"""NexusMart sample data — used throughout the Python Mastery Handbook."""

CUSTOMERS = [
    {"id": 1, "name": "Alice Chen", "email": "alice@example.com", "country": "US"},
    {"id": 2, "name": "Bob Singh", "email": "bob@example.com", "country": "UK"},
    {"id": 3, "name": "Carol Park", "email": "carol@example.com", "country": "US"},
    {"id": 4, "name": "David Lee", "email": "david@example.com", "country": "IN"},
    {"id": 5, "name": "Eve Martin", "email": "eve@example.com", "country": "DE"},
]

PRODUCTS = [
    {"id": 101, "name": "Laptop Pro 15", "category": "electronics", "price": 1299.99},
    {"id": 102, "name": "Wireless Mouse", "category": "electronics", "price": 29.99},
    {"id": 103, "name": "4K Monitor", "category": "electronics", "price": 449.99},
    {"id": 104, "name": "USB-C Hub", "category": "accessories", "price": 49.99},
]

ORDERS = [
    {"order_id": 1, "customer_id": 1, "product_id": 101, "qty": 1, "unit_price": 1299.99, "status": "completed"},
    {"order_id": 2, "customer_id": 1, "product_id": 102, "qty": 2, "unit_price": 29.99, "status": "completed"},
    {"order_id": 3, "customer_id": 2, "product_id": 103, "qty": 1, "unit_price": 449.99, "status": "completed"},
    {"order_id": 4, "customer_id": 3, "product_id": 101, "qty": 1, "unit_price": 1299.99, "status": "pending"},
    {"order_id": 5, "customer_id": 1, "product_id": 104, "qty": 1, "unit_price": 49.99, "status": "cancelled"},
]
```

### Canonical Facts to Remember:
| Fact | Detail |
|------|--------|
| **No Orders** | David (4) and Eve (5) have not placed any orders. |
| **Carol** | Only has order #4. |
| **Alice** | Has orders #1, #2, and #5. |
| **Pricing** | List price is `PRODUCTS.price`; paid price is `ORDERS.unit_price`. |

You are now ready to begin **Part 1**.


# Part 1: Introduction to Python

> **After Part 0** you have Python installed and NexusMart data ready. Here you learn **what Python is**, why it dominates data work, and how the ecosystem fits together.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Python installed | 0 |
| Optional: `nexusmart.py` copied | 0 |

**Not in this chapter:** bytecode (**2**), variables/memory (**3**), operators (**5**).

---

## Learning Objectives

1. State what Python is and who uses it in industry  
2. Contrast dynamic vs static and strong vs weak typing (preview)  
3. Name core **data engineering** libraries and what each does  
4. Explain three **Zen of Python** principles with examples  
5. Read a minimal service script and name each stage (fetch/transform/persist)  

---

## 1.1 What is Python?

### Formal Definition

**Python** is a high-level, interpreted, general-purpose programming language that emphasizes code readability and developer productivity. It supports multiple programming paradigms — including procedural, object-oriented, and functional programming — and provides automatic memory management through garbage collection.

### Purpose and Motivation

Python was designed to solve a specific problem: **programming languages were either powerful but hard to read, or easy to read but limited in capability.** Python bridges that gap. It provides the expressiveness and power needed for complex software while maintaining a syntax that reads almost like English pseudocode.

### Key Characteristics

| Characteristic | Description |
|---|---|
| **High-Level** | Abstracts away hardware details — memory management, pointer arithmetic, CPU registers are hidden |
| **Interpreted** | Executed line-by-line through an interpreter (technically compiled to bytecode first) |
| **Dynamically Typed** | Variable types are determined at runtime, not at compile time |
| **Strongly Typed** | Type coercion doesn't happen implicitly — `"5" + 3` raises a `TypeError` |
| **Garbage Collected** | Memory is managed automatically via reference counting + generational GC |
| **Multi-Paradigm** | Supports procedural, OOP, and functional styles |
| **Extensible** | Can call C/C++ libraries; can be embedded in other applications |

### What Python Is NOT

- Python is **not** a scripting-only language — it powers production systems at scale (Instagram, Spotify, Netflix).
- Python is **not** inherently slow — NumPy, Pandas, and PySpark delegate computation to optimized C/Fortran data pipelines.
- Python is **not** untyped — it is **dynamically** typed and **strongly** typed. Every object has a definite type at runtime.

---

## 1.2 History of Python

### Timeline

| Year | Milestone |
|---|---|
| **1989** | Guido van Rossum begins Python development during Christmas break at CWI (Netherlands) |
| **1991** | Python 0.9.0 released — included classes, exception handling, functions, core data types |
| **1994** | Python 1.0 released — `lambda`, `map`, `filter`, `reduce` added |
| **2000** | Python 2.0 released — list comprehensions, garbage collector, Unicode support |
| **2008** | Python 3.0 released — backward-incompatible rewrite focusing on consistency |
| **2020** | Python 2 officially sunsetted (January 1, 2020) |
| **2022** | Python 3.10 — structural pattern matching (`match-case`) |
| **2023** | Python 3.12 — improved error messages, performance optimizations |
| **2024** | Python 3.13 — experimental free-threaded mode (no-GIL) |

### Design Philosophy Origin

Guido van Rossum was frustrated with ABC language's limitations and wanted a language that was:
- Easy to read and write
- Extensible
- Suitable for everyday tasks
- Capable of interfacing with the operating system

The name "Python" comes from **Monty Python's Flying Circus**, not the snake — reflecting Guido's desire for the language to be fun.

---

## 1.3 Why Python Became Popular

### The Convergence of Factors

Python's rise to the #1 most popular language wasn't accidental. Several forces converged:

1. **Readability as a Feature**: In an era of increasingly complex software, Python's clean syntax reduced cognitive load.

2. **The Data Science Explosion (2010s)**: Libraries like NumPy, Pandas, Scikit-learn, and TensorFlow made Python the lingua franca of data science and machine learning.

3. **Web Development**: Django and Flask provided powerful web frameworks.

4. **Cloud and DevOps**: AWS, GCP, and Azure SDKs are Python-first. Infrastructure-as-code tools (Ansible, SaltStack) use Python.

5. **Education**: Universities adopted Python as the introductory programming language, creating a generation of Python-native developers.

6. **Community**: The Python Package Index (PyPI) hosts 500,000+ packages — virtually any task has a library.

### Python vs Other Languages (Why Engineers Choose Python)

| Factor | Python | Java | C++ | JavaScript |
|---|---|---|---|---|
| Learning Curve | Low | Medium | High | Medium |
| Syntax Verbosity | Minimal | High | Very High | Medium |
| Type System | Dynamic | Static | Static | Dynamic |
| Data Science Ecosystem | Dominant | Limited | Limited | Growing |
| Performance | Moderate | High | Very High | Moderate |
| Deployment Simplicity | High | Medium | Low | High |

---

## 1.4 Python in Industry

### Where Python is Used in Production

| Company | Use Case |
|---|---|
| **Google** | Core infrastructure, YouTube, AI/ML systems |
| **Netflix** | Content recommendation engine, data pipelines, monitoring |
| **Instagram** | Entire data engineering (Django), largest Django deployment in the world |
| **Spotify** | Data pipelines, recommendation algorithms, data engineering services |
| **Dropbox** | Desktop client (originally), server infrastructure |
| **Uber** | Demand forecasting, data processing pipelines |
| **JPMorgan** | Quantitative finance, risk modeling, trading systems |
| **NASA** | Scientific computing, mission planning |

### Industry Domains

- **Finance**: Algorithmic trading, risk analysis, regulatory compliance
- **Healthcare**: Medical imaging (TensorFlow/PyTorch), clinical data analysis
- **E-commerce**: Recommendation engines, inventory management, analytics
- **Telecommunications**: Network monitoring, log analysis, automation
- **Government**: Data analysis, automation, open data initiatives

---

## 1.5 Python in Data Engineering

### Why Python is the Primary Language for Data Engineering

Data Engineering involves building and maintaining the infrastructure that enables data flow — from source systems to analytics platforms. Python dominates this field for several reasons:

| Reason | Explanation |
|---|---|
| **Apache Airflow** | The most popular workflow orchestrator, written in Python, configured in Python |
| **PySpark** | Python API for Apache Spark — the industry standard for distributed processing |
| **Pandas** | The de facto standard for data manipulation in Python |
| **dbt** | While SQL-first, dbt's extensibility relies on Python (Jinja templating, custom macros) |
| **Cloud SDKs** | `boto3` (AWS), `google-cloud-python` (GCP), `azure-sdk-for-python` (Azure) are all Python-first |
| **ETL/ELT Tools** | Most modern ETL frameworks (Luigi, Prefect, Dagster, Mage) are Python-based |
| **API Integration** | `requests`, `httpx`, `aiohttp` make API data extraction straightforward |
| **Testing** | `pytest` enables robust data pipeline testing |

### Data Engineer's Python Toolkit

```python
# Core Data Engineering Libraries
import pandas as pd           # Tabular data processing
import pyspark                # Distributed processing
from airflow import DAG       # Workflow orchestration
import boto3                  # AWS services
import sqlalchemy             # Database connectivity
import requests               # API calls
import json                   # JSON processing
import logging                # Production logging
import pytest                 # Testing
```

### What a Data Engineer Does with Python

1. **Extract** data from APIs, databases, files, streams
2. **Transform** data — cleaning, joining, aggregating, validating
3. **Load** data into warehouses, data lakes, databases
4. **Orchestrate** workflows — scheduling, dependency management, retries
5. **Monitor** pipeline health — logging, alerting, metrics
6. **Test** data quality — schema validation, row counts, null checks

---

## 1.6 Python in Data Science

### The Data Science Stack

| Layer | Tools |
|---|---|
| **Data Manipulation** | Pandas, Polars, NumPy |
| **Visualization** | Matplotlib, Seaborn, Plotly |
| **Machine Learning** | Scikit-learn, XGBoost, LightGBM |
| **Deep Learning** | TensorFlow, PyTorch, Keras |
| **NLP** | spaCy, Hugging Face Transformers, NLTK |
| **Statistical Analysis** | SciPy, StatsModels |
| **Notebooks** | Jupyter, Google Colab |

### Why This Matters for Data Engineers

Data Engineers build the infrastructure that Data Scientists depend on. Understanding the data science stack helps you:
- Design schemas that align with how data scientists query data
- Build pipelines that produce analysis-ready datasets
- Optimize data formats for ML training (Parquet, Delta Lake)
- Collaborate effectively across the data team

---

## 1.7 Python in Automation

### Automation Use Cases

| Category | Examples |
|---|---|
| **File Operations** | Rename files, organize directories, batch convert formats |
| **Web Scraping** | Extract data from websites (BeautifulSoup, Scrapy, Selenium) |
| **System Administration** | Server provisioning, log rotation, backup scripts |
| **Testing** | Automated UI testing, API testing, regression testing |
| **Report Generation** | Automated dashboards, PDF reports, email notifications |
| **Data Pipelines** | Scheduled ETL jobs, data validation, data migration |

### Example: Automating a Simple ETL Task

```python
import csv
import json
from datetime import datetime

def extract(filepath):
    """Read raw CSV data."""
    with open(filepath, 'r') as f:
        return list(csv.DictReader(f))

def transform(records):
    """Clean and enrich data."""
    cleaned = []
    for record in records:
        record['amount'] = float(record['amount'])
        record['processed_at'] = datetime.now().isoformat()
        if record['amount'] > 0:
            cleaned.append(record)
    return cleaned

def load(records, output_path):
    """Write processed data."""
    with open(output_path, 'w') as f:
        json.dump(records, f, indent=2)

# Pipeline execution
raw_data = extract('sales.csv')
clean_data = transform(raw_data)
load(clean_data, 'processed_sales.json')
```

---

## 1.8 Python Ecosystem

### The Python Ecosystem Architecture

| Component | Description | Examples |
|---|---|---|
| **CPython** | The reference implementation (default Python) | What you install from python.org |
| **Standard Library** | Built-in modules shipped with Python | `os`, `sys`, `json`, `csv`, `datetime`, `pathlib` |
| **PyPI** | Python Package Index — third-party packages | 500,000+ packages |
| **pip** | Package installer for Python | `pip install pandas` |
| **Virtual Environments** | Isolated dependency environments | `venv`, `virtualenv`, `conda` |
| **Frameworks** | Full application frameworks | Django, Flask, FastAPI |
| **Scientific Stack** | Numerical and data libraries | NumPy, SciPy, Pandas |
| **Build Tools** | Packaging and distribution | `setuptools`, `poetry`, `hatch` |
| **Testing** | Testing frameworks | `pytest`, `unittest`, `tox` |
| **Linting/Formatting** | Code quality tools | `ruff`, `black`, `mypy`, `flake8` |

### Dependency Management Landscape

| Tool | Purpose | When to Use |
|---|---|---|
| **pip + requirements.txt** | Basic dependency management | Simple projects, scripts |
| **pip + pyproject.toml** | Modern dependency specification | New projects (PEP 621) |
| **Poetry** | Full dependency management + packaging | Libraries, applications |
| **conda** | Language-agnostic package manager | Data science, scientific computing |
| **pipenv** | pip + virtualenv combined | Application development |
| **uv** | Ultra-fast pip replacement (Rust-based) | Any project (modern alternative) |

---

## 1.9 Python Philosophy — The Zen of Python

### The Guiding Principles

The Zen of Python (PEP 20) is accessible by running:

```python
>>> import this
```

### Key Principles Explained

| Principle | Meaning | Practical Application |
|---|---|---|
| **Beautiful is better than ugly** | Code should be aesthetically pleasing | Use consistent formatting, meaningful names |
| **Explicit is better than implicit** | Don't hide behavior | Avoid magic; make intentions clear |
| **Simple is better than complex** | Prefer straightforward solutions | Don't over-engineer |
| **Complex is better than complicated** | If complexity is needed, keep it organized | Use abstractions, not tangled logic |
| **Flat is better than nested** | Avoid deep nesting | Use early returns, guard clauses |
| **Readability counts** | Code is read far more than written | Optimize for the reader |
| **Errors should never pass silently** | Handle exceptions properly | Don't use bare `except:` |
| **In the face of ambiguity, refuse the temptation to guess** | Be explicit about edge cases | Validate inputs, document assumptions |
| **There should be one obvious way to do it** | Consistency over cleverness | Follow established patterns |
| **Now is better than never** | Ship working code | Don't wait for perfect |

### The Pythonic Way

"Pythonic" code follows community conventions and idioms:

```python
# Non-Pythonic
result = []
for i in range(len(items)):
    if items[i] > 0:
        result.append(items[i] * 2)

# Pythonic
result = [x * 2 for x in items if x > 0]
```

```python
# Non-Pythonic
f = open('data.csv')
try:
    data = f.read()
finally:
    f.close()

# Pythonic
with open('data.csv') as f:
    data = f.read()
```

```python
# Non-Pythonic
if len(my_list) > 0:
    process(my_list)

# Pythonic
if my_list:
    process(my_list)
```

---

## Worked Example: Trace a Minimal ETL Script

### Input

A CSV file `sales.csv` with columns `amount`, `status`.

### Code

```python
import csv
import json
from datetime import datetime

def extract(filepath):
    with open(filepath, encoding="utf-8") as f:
        return list(csv.DictReader(f))

def transform(records):
    cleaned = []
    for record in records:
        amount = float(record["amount"])
        if amount > 0:
            record["processed_at"] = datetime.now().isoformat()
            cleaned.append(record)
    return cleaned

def load(records, output_path):
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

raw = extract("sales.csv")
clean = transform(raw)
load(clean, "processed_sales.json")
```

### Execution Trace (high level)

```
1. import csv, json, datetime — bind names to module objects
2. def extract / transform / load — create function objects (bodies not run yet)
3. extract("sales.csv") — open file, read rows into list of dicts
4. transform(raw) — loop records, filter amount > 0, add timestamp
5. load(clean, ...) — write JSON array to disk
```

You will understand **names, objects, and functions** behind this trace in **Parts 2–3**.

---

## Key Takeaways

| Aspect | Key Takeaway |
|---|---|
| **What** | High-level, multi-paradigm, dynamically & strongly typed language |
| **Who** | Created by Guido van Rossum in 1989 |
| **Why Popular** | Readability + ecosystem + data science / DE adoption |
| **Data Engineering** | ETL, Airflow, Spark (PySpark), cloud SDKs, testing |
| **Philosophy** | Readability, explicitness, one obvious way |

---

## Practice Problems

1. Run `import this` and pick three lines; write one sentence each on how they apply to pipeline code.  
2. List five Python libraries used in data engineering and one sentence per library.  
3. Rewrite the non-Pythonic `for i in range(len(items))` loop from §1.9 in Pythonic form.  
4. Sketch (on paper) extract → transform → load for NexusMart orders (no code required).  

---

## Interview Questions

**Beginner:** What is Python used for in data engineering? — ETL, orchestration, APIs, Spark, cloud automation.  

**Intermediate:** Dynamic vs static typing? — Python checks types at runtime; Java/C++ at compile time.  

**Advanced:** Why is Python popular despite being slower than C? — Developer speed, libraries (NumPy/Pandas/Spark), ecosystem, glue language.  

---

## Professional Notes

- Prefer **readable** pipeline code over clever one-liners — you will debug at 2 a.m.  
- Learn **one** orchestrator (Airflow) and **one** processing layer (Pandas or Spark) after this handbook.  
- Version-pin dependencies in real projects (**Part 15**).  

---

## What's Next

**Part 2: How Python Works Internally** — bytecode, PVM, typing axes, GIL.

---

## Revision Checklist

- [ ] Can you explain what makes Python "dynamically typed" vs "statically typed"?
- [ ] Can you explain the difference between "dynamically typed" and "weakly typed"?
- [ ] Can you name 5 companies using Python in production and what they use it for?
- [ ] Can you list the core Python libraries used in Data Engineering?
- [ ] Can you explain 3 principles from the Zen of Python with practical examples?
- [ ] Can you describe the Python ecosystem (CPython, pip, PyPI, venv)?
- [ ] Can you articulate why Python dominates Data Engineering over other languages?
- [ ] Can you write a simple ETL pipeline in pure Python?
- [ ] Do you know when Python 2 was sunsetted and why Python 3 was a breaking change?
- [ ] Can you explain what "Pythonic" code means with before/after examples?

---




# Part 2: How Python Works Internally

> **After Part 1** you know what Python is. Here you learn **how CPython runs your code** — bytecode, the PVM, typing axes, and the GIL.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| What Python is; basic script structure | 1 |

**Not in this chapter:** variable/memory model (**3**), collection internals (**7**).

---

## Learning Objectives

1. Explain compile-then-interpret execution  
2. Use `dis` to read bytecode  
3. Distinguish dynamic vs strong vs duck typing  
4. Describe the GIL and practical workarounds  

---

## 2.1 Interpreted vs Compiled Languages

### Formal Definition

A **compiled language** translates the entire source code into machine code (native binary) before execution. The resulting binary runs directly on the CPU.

An **interpreted language** translates and executes source code line-by-line (or statement-by-statement) at runtime through an interpreter program.

### The Reality: Python is BOTH

> **Common misconception**: "Python is an interpreted language."
>
> **Correct understanding**: Python is compiled to **bytecode**, which is then **interpreted** by the Python Virtual Machine. It's a two-step process.

| Step | What Happens | Output |
|---|---|---|
| **Step 1: Compilation** | Source code (`.py`) → Bytecode (`.pyc`) | Platform-independent bytecode |
| **Step 2: Interpretation** | Bytecode → Executed by PVM | Program output |

### Why This Matters

Understanding that Python compiles to bytecode explains several behaviors:
- **SyntaxError** is caught **before** execution — because compilation happens first
- **NameError** is caught **during** execution — because name resolution happens at runtime
- `.pyc` files in `__pycache__/` are cached bytecode — not compiled machine code

```python
# This file has a NameError on line 5 and a SyntaxError on line 8

x = 10                    # Line 1
y = 20                    # Line 2
print(x + y)              # Line 3
print(z)                  # Line 5 — NameError (runtime)
                          # Line 6
                          # Line 7
if True                   # Line 8 — SyntaxError (compilation) ← THIS is caught FIRST
    print("hello")
```

**Python will report the SyntaxError first** because compilation (where syntax is checked) happens before execution (where names are resolved).

### Comparison Table

| Aspect | Compiled (C, Go, Rust) | Interpreted (old BASIC) | Python (Hybrid) |
|---|---|---|---|
| Translation | Entire program → machine code | Line by line at runtime | Source → bytecode → PVM |
| Error Detection | Compile-time + runtime | Runtime only | Compile-time (syntax) + runtime |
| Speed | Very fast (native) | Slow | Moderate (bytecode) |
| Portability | Platform-specific binary | Needs interpreter | Bytecode is portable |
| Output File | `.exe`, `.out`, binary | None | `.pyc` (bytecode) |

---

## 2.2 CPython

### Formal Definition

**CPython** is the **reference implementation** of the Python programming language, written in C. When you download Python from [python.org](https://python.org), you get CPython.

### Why It's Called "CPython"

The name distinguishes it from other Python implementations:

| Implementation | Written In | Purpose |
|---|---|---|
| **CPython** | C | Reference implementation, most widely used |
| **Jython** | Java | Runs Python on the JVM |
| **IronPython** | C# | Runs Python on .NET CLR |
| **PyPy** | RPython | JIT-compiled, faster execution |
| **MicroPython** | C | Python for microcontrollers |
| **Cython** | C/Python | Compiles Python to C for speed |

### CPython Internals: Key Components

1. **Lexer/Tokenizer** — Breaks source code into tokens
2. **Parser** — Builds an Abstract Syntax Tree (AST) from tokens
3. **Compiler** — Generates bytecode from the AST
4. **Virtual Machine (PVM)** — Executes bytecode instructions

### The Global Interpreter Lock (GIL)

CPython has a **Global Interpreter Lock (GIL)** — a mutex that allows only one thread to execute Python bytecode at a time.

| Aspect | Detail |
|---|---|
| **What** | A lock that prevents multiple threads from executing Python bytecode simultaneously |
| **Why** | Simplifies CPython's memory management (reference counting is not thread-safe) |
| **Impact** | CPU-bound multithreading doesn't achieve true parallelism |
| **Workaround** | Use `multiprocessing` for CPU-bound tasks, `threading` for I/O-bound tasks |
| **Future** | Python 3.13+ introduces experimental free-threaded mode (no-GIL) |

**Data Engineering Relevance**: The GIL is why Spark uses separate processes (JVM) rather than threads for parallel data processing. Understanding the GIL explains why you use `multiprocessing` in data pipelines.

---

## 2.3 Source Code → Bytecode → Python Virtual Machine

### The Execution Pipeline

![Python Execution Model](diagrams/python_execution_model.png)

### Step-by-Step Breakdown

#### Step 1: Tokenization (Lexical Analysis)

The lexer breaks source code into **tokens** — the smallest meaningful units.

```python
# Source code
total = price * quantity + tax
```

Tokens produced:
```
NAME 'total'
OP '='
NAME 'price'
OP '*'
NAME 'quantity'
OP '+'
NAME 'tax'
NEWLINE
```

#### Step 2: Parsing (Syntax Analysis)

The parser takes tokens and builds an **Abstract Syntax Tree (AST)** — a tree representation of the program's structure.

```python
# You can inspect the AST yourself
import ast

source = "total = price * quantity + tax"
tree = ast.parse(source)
print(ast.dump(tree, indent=2))
```

#### Step 3: Compilation (Bytecode Generation)

The compiler traverses the AST and generates **bytecode** — a set of low-level instructions for the PVM.

```python
# You can inspect bytecode with the dis module
import dis

def calculate(price, quantity, tax):
    total = price * quantity + tax
    return total

dis.dis(calculate)
```

Output:
```
  2           0 LOAD_FAST                0 (price)
              2 LOAD_FAST                1 (quantity)
              4 BINARY_OP                5 (*)
              6 LOAD_FAST                2 (tax)
              8 BINARY_OP                0 (+)
             10 STORE_FAST               3 (total)

  3          12 LOAD_FAST                3 (total)
             14 RETURN_VALUE
```

| Bytecode Instruction | Meaning |
|---|---|
| `LOAD_FAST 0` | Push the value of parameter 0 (`price`) onto the stack |
| `BINARY_OP` | Pop two values, apply operator (*, +, etc.), push result |
| `STORE_FAST 3` | Pop value and store in local variable 3 (`total`) |
| `RETURN_VALUE` | Return top of stack |

#### Step 4: PVM Execution

The Python Virtual Machine is a **stack-based virtual machine**. It processes bytecode instructions by pushing and popping values from an evaluation stack.

### Bytecode Caching: `__pycache__`

When Python imports a module, it caches the compiled bytecode:

```
my_project/
├── utils.py
├── __pycache__/
│   └── utils.cpython-312.pyc    # Cached bytecode for Python 3.12
```

- Bytecode is **NOT cached for the main script** (`python main.py`) — only for imported modules
- The `.pyc` filename includes the Python version to avoid conflicts
- If the source `.py` file is newer than `.pyc`, Python recompiles automatically

---

## 2.4 Python Execution Model

### Everything is Runtime

In Python, **almost everything happens at runtime**:

| What | When It Happens | Example |
|---|---|---|
| **Syntax checking** | Compile time | `if True:` missing colon → caught before execution |
| **Name resolution** | Runtime | `print(x)` — Python looks up `x` at execution time |
| **Type checking** | Runtime | `"5" + 3` — TypeError raised when this line executes |
| **Function definition** | Runtime | `def` creates a function object when that line executes |
| **Class definition** | Runtime | `class` creates a class object when that block executes |
| **Import** | Runtime | `import os` executes the module code when this line runs |

### Execution is Top-Down, Sequential

```python
# Python executes this file top to bottom

print("Step 1")           # Executes immediately

def greet(name):           # Creates function object (does NOT execute body)
    print(f"Hello {name}")

print("Step 2")           # Executes next

greet("Alice")            # NOW the function body executes

print("Step 3")           # Executes last
```

Output:
```
Step 1
Step 2
Hello Alice
Step 3
```

### Code Objects

Every block of code in Python is represented internally as a **code object** (`types.CodeType`):

```python
def add(a, b):
    return a + b

# The function object contains a code object
print(type(add.__code__))          # <class 'code'>
print(add.__code__.co_varnames)    # ('a', 'b')
print(add.__code__.co_consts)      # (None,)
print(add.__code__.co_stacksize)   # 2
```

---

## 2.5 Dynamic Typing

### Formal Definition

**Dynamic typing** means that the type of a variable is determined at **runtime**, not at compile time. Variables don't have types — **objects** have types. Variables are just names bound to objects.

### ⚠️ Common Mental Model Mistake

> **❌ Wrong Mental Model**: "The variable `x` is of type `int`."
>
> **✅ Correct Mental Model**: "The name `x` is currently bound to an `int` object."

### How Dynamic Typing Works

```python
x = 42           # x is bound to an int object
print(type(x))   # <class 'int'>

x = "hello"      # x is now rebound to a str object
print(type(x))   # <class 'str'>

x = [1, 2, 3]    # x is now rebound to a list object
print(type(x))   # <class 'list'>
```

**The name `x` doesn't change type — it simply points to different objects.**

### Static vs Dynamic Typing

| Aspect | Static Typing (Java, C++) | Dynamic Typing (Python) |
|---|---|---|
| Type declaration | Required: `int x = 42;` | Not needed: `x = 42` |
| Type checking | Compile time | Runtime |
| Reassignment | Cannot change type | Can rebind to any type |
| Performance | Faster (type known at compile time) | Slower (type checked at runtime) |
| Flexibility | Less flexible | More flexible |
| Safety | Catches type errors early | Type errors found at runtime |

### Type Hints (PEP 484)

Python 3.5+ supports **type hints** — annotations that document expected types without enforcing them at runtime:

```python
def process_record(name: str, age: int) -> dict:
    return {"name": name, "age": age}

# Type hints are NOT enforced by Python itself
result = process_record(42, "hello")  # This RUNS without error!
```

Type hints are used by:
- **mypy** — Static type checker (catches errors before running)
- **IDE** — Provides better autocomplete and error highlighting
- **Documentation** — Makes function signatures clearer

### Data Engineering Relevance

Dynamic typing means your pipeline can process data of unexpected types. Always validate:

```python
def process_amount(amount):
    if not isinstance(amount, (int, float)):
        raise TypeError(f"Expected numeric type, got {type(amount).__name__}")
    return round(amount, 2)
```

---

## 2.6 Strong Typing

### Formal Definition

**Strong typing** means that Python does **not** perform implicit type coercion between unrelated types. Operations between incompatible types raise a `TypeError` rather than silently converting.

### ⚠️ Common Mental Model Mistake

> **❌ Wrong Mental Model**: "Python is weakly typed because it doesn't require type declarations."
>
> **✅ Correct Mental Model**: "Python is dynamically typed (types checked at runtime) AND strongly typed (no implicit coercion). These are independent axes."

### Strong vs Weak Typing

```python
# PYTHON (Strong Typing) — raises TypeError
>>> "5" + 3
TypeError: can only concatenate str (not "int") to str

# JAVASCRIPT (Weak Typing) — silently coerces
>>> "5" + 3
"53"        // string concatenation!

# PYTHON — explicit conversion required
>>> int("5") + 3
8
>>> "5" + str(3)
"53"
```

### The Two Axes of Type Systems

| | **Static** (types at compile time) | **Dynamic** (types at runtime) |
|---|---|---|
| **Strong** (no implicit coercion) | Java, Haskell, Rust | **Python**, Ruby |
| **Weak** (implicit coercion) | C (int → float) | JavaScript, PHP |

### Explicit Conversions in Python

```python
# Python requires you to be explicit
int("42")         # str → int
float("3.14")     # str → float
str(42)           # int → str
list("abc")       # str → list: ['a', 'b', 'c']
bool(0)           # int → bool: False
bool("")          # str → bool: False
```

### Exception: Numeric Promotion

Python does perform **one** implicit conversion — numeric widening:

```python
# int + float → float (implicit promotion)
result = 5 + 3.14    # result is 8.14 (float)

# int + complex → complex (implicit promotion)
result = 5 + 2j      # result is (5+2j) (complex)
```

This is mathematically safe and doesn't lose information.

---

## 2.7 Duck Typing

### Formal Definition

**Duck typing** is a programming style where an object's suitability is determined by the presence of certain methods and properties, rather than the object's type itself.

> "If it walks like a duck and quacks like a duck, then it must be a duck."

### How Duck Typing Works

```python
class Duck:
    def quack(self):
        return "Quack!"
    
    def walk(self):
        return "Waddle waddle"

class Person:
    def quack(self):
        return "I'm quacking like a duck!"
    
    def walk(self):
        return "Walking normally"

# This function doesn't care about the type — only about behavior
def make_it_quack(thing):
    print(thing.quack())

make_it_quack(Duck())     # "Quack!"
make_it_quack(Person())   # "I'm quacking like a duck!"
# Works because both have a .quack() method
```

### Duck Typing in Practice

Python's built-in operations use duck typing extensively:

```python
# len() works on anything with __len__
len([1, 2, 3])      # list has __len__
len("hello")         # str has __len__
len({1, 2, 3})       # set has __len__

# for loop works on anything with __iter__
for item in [1, 2, 3]:      pass  # list is iterable
for char in "hello":         pass  # str is iterable
for key in {"a": 1}:         pass  # dict is iterable

# + works on anything with __add__
[1, 2] + [3, 4]      # list concatenation
"hello" + " world"   # string concatenation
(1, 2) + (3, 4)      # tuple concatenation
```

### Duck Typing vs Explicit Type Checking

```python
# ❌ Non-Pythonic (checking types explicitly)
def get_length(obj):
    if isinstance(obj, (list, tuple, str, dict, set)):
        return len(obj)
    raise TypeError("Unsupported type")

# ✅ Pythonic (duck typing — just try it)
def get_length(obj):
    return len(obj)  # Works if obj has __len__, raises TypeError if not
```

### EAFP vs LBYL

| Style | Meaning | Example |
|---|---|---|
| **LBYL** | Look Before You Leap | Check type/condition before acting |
| **EAFP** | Easier to Ask Forgiveness than Permission | Try it; handle exceptions if it fails |

```python
# LBYL (Less Pythonic)
if hasattr(obj, 'read'):
    data = obj.read()

# EAFP (More Pythonic)
try:
    data = obj.read()
except AttributeError:
    raise TypeError("Object must be file-like")
```

### Data Engineering Relevance

Duck typing is powerful in data pipelines:

```python
def write_records(output, records):
    """Works with any file-like object — real files, StringIO, BytesIO, S3 objects."""
    for record in records:
        output.write(json.dumps(record) + '\n')

# Works with actual files
with open('data.jsonl', 'w') as f:
    write_records(f, records)

# Works with in-memory buffers (for testing)
import io
buffer = io.StringIO()
write_records(buffer, records)
```

---

## Performance Considerations

| Aspect | Impact |
|---|---|
| **Dynamic typing** | Each operation requires runtime type checking → slower than statically typed languages |
| **Bytecode interpretation** | PVM interprets bytecode, not native machine code → ~10-100x slower than C |
| **GIL** | Limits CPU-bound parallelism to single-threaded in CPython |
| **Object overhead** | Every value is a full object with type info, reference count → higher memory than C |

### Mitigations

| Strategy | How It Helps |
|---|---|
| **NumPy/Pandas** | Delegate computation to C/Fortran data pipelines |
| **PySpark** | Distributes processing across JVM workers |
| **Cython** | Compiles Python to C with static type declarations |
| **PyPy** | JIT compilation makes pure Python 4-10x faster |
| **C Extensions** | Write performance-critical code in C, call from Python |
| **multiprocessing** | Bypass GIL with separate processes |

---

## Worked Example: Inspect Bytecode with `dis`

### Code

```python
import dis

def add_tax(price, rate):
    return price * (1 + rate)

dis.dis(add_tax)
```

### Execution Trace (what you do)

```
1. Module loads — function object `add_tax` created at def time
2. dis.dis(add_tax) — prints bytecode for add_tax.__code__, not run user data yet
3. add_tax(100, 0.07) — PVM runs bytecode: load args, multiply, add, return
```

### Sample bytecode (abbreviated)

```
LOAD_FAST price
LOAD_FAST rate
BINARY_OP           # 1 + rate  (simplified order may vary by version)
...
RETURN_VALUE
```

**Takeaway:** Syntax errors fail at **compile** time; `NameError` at **run** time.

---

## Key Takeaways

| Concept | Key Takeaway |
|---|---|
| **Execution** | Source → bytecode → PVM (two-step, not purely interpreted) |
| **CPython** | Default implementation, written in C, has GIL |
| **Dynamic Typing** | Types belong to objects, not variables; checked at runtime |
| **Strong Typing** | No implicit coercion — `"5" + 3` raises TypeError |
| **Duck Typing** | Behavior matters, not type — "if it quacks like a duck..." |
| **GIL** | Limits CPU-bound threading; use multiprocessing instead |

## Practice Problems

1. Run `dis.dis` on a one-line `lambda x: x * 2` assigned to a name.  
2. Explain in one paragraph why `SyntaxError` appears before `NameError` for a file with both.  
3. Give one example of duck typing from the standard library (`len`, `for`, etc.).  
4. Write EAFP vs LBYL versions of “read attribute `read` if file-like.”  

---

## Interview Questions

**Beginner:** Is Python compiled or interpreted? — Both: source → bytecode → PVM.  

**Intermediate:** What is the GIL? — One thread executes Python bytecode at a time in CPython; use multiprocessing for CPU-bound work.  

**Advanced:** Dynamic vs strong typing in Python? — Dynamic = runtime types on objects; strong = no silent `"5" + 3`.  

---

## Professional Notes

- **Profile before blaming Python** — often NumPy/Pandas/Spark do heavy work in C/JVM.  
- **I/O-bound** pipelines: threading can help despite GIL; **CPU-bound**: multiprocessing.  
- Cache imports in long-running services; avoid heavy work at **Airflow DAG parse time** (**Part 22**).  

---

## What's Next

**Part 3: Variables, Objects, and References** — the mental model everything else depends on.

---

## Revision Checklist

- [ ] Can you explain the difference between compilation and interpretation?
- [ ] Can you explain why Python is considered "both compiled and interpreted"?
- [ ] Can you describe the 4 stages: tokenization → parsing → compilation → execution?
- [ ] Can you use the `dis` module to inspect bytecode?
- [ ] Can you explain what `__pycache__` contains and why?
- [ ] Can you explain the GIL and its implications for multithreading?
- [ ] Can you distinguish between dynamic typing and weak typing?
- [ ] Can you give an example of duck typing in practice?
- [ ] Can you explain EAFP vs LBYL with code examples?
- [ ] Can you explain why SyntaxError is caught before NameError?

---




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

**Part 7: Collections and Data Structures** — lists, dicts, sets (continue at START_HERE.md).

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




# Part 7: Collections and Data Structures

> **After Parts 4–6** you understand scalar types and strings. Here you master **lists, tuples, sets, and dicts** — the structures behind every REST API payload, service-layer object, cache entry, and database row mapping.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Variables as references; mutability vs rebinding | 3 |
| Built-in types; truthiness | 4 |
| `in` complexity preview; `+=` on lists vs ints | 5 |
| String immutability; basic slicing | 6 |
| NexusMart dataset introduced (`CUSTOMERS`, `ORDERS`) | 0 |

**Not in this chapter:** iterator protocol details (**12**), custom classes (**16**), `collections.abc` ABCs (**19**).

---

## Learning Objectives

1. Choose the right collection for lookup, ordering, and deduplication  
2. Explain list/dict/set **internals** and **Big-O** for common operations  
3. Avoid **aliasing**, **shallow copy**, and **`append()` returns None** bugs  
4. Use **`defaultdict`**, **`Counter`**, and **`deque`** in data engineering services (grouping, metrics, queues)  
5. Join NexusMart `CUSTOMERS` and `ORDERS` using dict lookups  
6. **Build, inspect, and traverse** nested structures (`list` of `dict`) — the shape behind every NexusMart example  

---

## Overview

Python's built-in collections are the workhorses of every Python program. Understanding their **internal implementation** is what separates a competent developer from an excellent one.

| Collection | Ordered | Mutable | Duplicates | Internal Structure |
|---|---|---|---|---|
| `list` | ✅ Yes | ✅ Yes | ✅ Yes | Dynamic array |
| `tuple` | ✅ Yes | ❌ No | ✅ Yes | Fixed array |
| `set` | ❌ No | ✅ Yes | ❌ No | Hash table |
| `frozenset` | ❌ No | ❌ No | ❌ No | Hash table |
| `dict` | ✅ Yes (3.7+) | ✅ Yes | Keys: ❌ | Hash table |

> **NexusMart data shape:** Examples in this chapter import `CUSTOMERS`, `ORDERS`, and `PRODUCTS` from `nexusmart.py` — each is a **`list` of `dict`** (rows and columns). The **full explanation** (how that structure is created, accessed, joined, and copied) is in **§7.4.1** after dictionary basics. If `from nexusmart import ORDERS` confuses you before you reach §7.4.1, jump there first, then return to §7.2 namedtuple and the rest.

---

## 7.1 Lists

### Formal Definition

A **list** is a mutable, ordered sequence that can hold objects of any type. Internally, it is implemented as a **dynamic array of pointers** to Python objects.

### Internal Structure: Dynamic Array

```text
    PyListObject
   +---------------+
   | ob_refcnt     |            Dynamic Array of Pointers (Allocated: 8)
   | ob_type       |            +----+----+----+----+----+----+----+----+
   | ob_size: 5    |            | [0]| [1]| [2]| [3]| [4]| [5]| [6]| [7]|
   | allocated: 8  |            +--+-+--+-+--+-+--+-+--+-+----+----+----+
   | ob_item ----------.           |    |    |    |    |  \___   ___/
   +---------------+   |           |    |    |    |    |      \ /
                       |           v    v    v    v    v    Empty (Reserved)
                       '--------> [10] [20] [30] [40] [50]
                                  Int Objects on Heap
```

A Python list is **not** a linked list. It's a contiguous array of **pointers** (references) to objects stored elsewhere in memory.

```c
// CPython's list structure (simplified)
typedef struct {
    PyObject_VAR_HEAD
    PyObject **ob_item;    // Pointer to array of pointers
    Py_ssize_t allocated;  // Allocated capacity (≥ length)
} PyListObject;
```

| Field | Description |
|---|---|
| `ob_size` | Current number of elements (length) |
| `ob_item` | Pointer to the array of element pointers |
| `allocated` | Total allocated slots (capacity ≥ length) |

### Over-Allocation Strategy

When a list needs to grow, CPython **over-allocates** to avoid resizing on every `append()`:

```python
import sys

sizes = []
lst = []
for i in range(25):
    lst.append(i)
    sizes.append(sys.getsizeof(lst))

# Capacity grows in chunks: 0 → 4 → 8 → 16 → 24 → 32 → ...
# NOT one-by-one — this makes append() amortized O(1)
```

### Complexity Analysis

| Operation | Average | Worst | Notes |
|---|---|---|---|
| `lst[i]` (index) | O(1) | O(1) | Direct array access |
| `lst.append(x)` | **O(1)*** | O(n) | *Amortized — occasional resize is O(n) |
| `lst.insert(0, x)` | O(n) | O(n) | Must shift all elements right |
| `lst.pop()` | O(1) | O(1) | Remove from end |
| `lst.pop(0)` | O(n) | O(n) | Must shift all elements left |
| `x in lst` | O(n) | O(n) | Linear scan |
| `lst.remove(x)` | O(n) | O(n) | Scan + shift |
| `lst.sort()` | O(n log n) | O(n log n) | Timsort |
| `len(lst)` | O(1) | O(1) | Stored as attribute |
| `lst[i:j]` (slice) | O(j-i) | O(n) | Creates new list |
| `lst.extend(other)` | O(k) | O(k) | k = len(other) |

### ⚠️ Mental Model: append() Returns None

> **❌ Wrong Mental Model**: "`my_list.append(x)` returns the new list."
>
> **✅ Correct Mental Model**: "`append()`, `sort()`, `reverse()`, and other in-place mutating methods return `None`. They modify the list and return nothing."
>
> **Why Beginners Get Confused**: In other languages, chaining like `list.add(x).add(y)` is common. In Python, mutation methods return `None` to signal that the operation was in-place.

```python
# ❌ Common bug
result = [1, 2, 3].append(4)
print(result)    # None (NOT [1, 2, 3, 4]!)

# ✅ Correct usage
lst = [1, 2, 3]
lst.append(4)    # Modifies lst in-place, returns None
print(lst)       # [1, 2, 3, 4]

# Same for sort()
sorted_list = [3, 1, 2].sort()
print(sorted_list)    # None!

# Use sorted() to get a NEW sorted list
sorted_list = sorted([3, 1, 2])  # Returns new list: [1, 2, 3]
```

### List Operations

```python
# Creation
lst = [1, 2, 3]
lst = list(range(10))
lst = [0] * 10              # [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
lst = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]

# Adding elements
lst.append(4)               # Add to end: O(1) amortized
lst.insert(0, -1)           # Add at index: O(n)
lst.extend([5, 6])          # Add multiple: O(k)
lst += [7, 8]               # Same as extend (in-place for lists)

# Removing elements
lst.pop()                   # Remove and return last: O(1)
lst.pop(0)                  # Remove and return first: O(n)
lst.remove(3)               # Remove first occurrence of value 3: O(n)
del lst[2]                  # Remove by index: O(n)
lst.clear()                 # Remove all: O(n)

# Searching
lst = [10, 20, 30, 20, 40]
lst.index(20)               # 1 (first occurrence)
lst.count(20)               # 2
20 in lst                   # True: O(n)

# Sorting
lst.sort()                  # In-place sort: O(n log n)
lst.sort(reverse=True)      # Descending
lst.sort(key=str.lower)     # Custom key function
sorted_lst = sorted(lst)    # Returns NEW sorted list

# Copying
shallow = lst.copy()        # Shallow copy
shallow = lst[:]            # Shallow copy (slice)
shallow = list(lst)         # Shallow copy (constructor)

import copy
deep = copy.deepcopy(lst)   # Deep copy (for nested lists)
```

### ⚠️ Shallow vs Deep Copy

> **❌ Wrong Mental Model**: "`.copy()` gives me a completely independent copy."
>
> **✅ Correct Mental Model**: "`.copy()` creates a new list but the **elements inside still point to the same objects**. For nested structures (list of lists), the inner lists are shared."

```python
# Shallow copy trap with nested lists
original = [[1, 2], [3, 4]]
shallow = original.copy()

shallow[0].append(99)       # Mutates the SHARED inner list
print(original)             # [[1, 2, 99], [3, 4]] — Surprise!
print(shallow)              # [[1, 2, 99], [3, 4]]

# Deep copy — fully independent
import copy
original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)

deep[0].append(99)
print(original)             # [[1, 2], [3, 4]] — Unaffected
print(deep)                 # [[1, 2, 99], [3, 4]]
```

### List Slicing and Copy Semantics (Quick Reference)

| Expression | Copies outer list? | Copies inner objects? |
|------------|-------------------|---------------------|
| `lst[:]` | Yes (shallow) | No — shared |
| `lst.copy()` | Yes (shallow) | No — shared |
| `list(lst)` | Yes (shallow) | No — shared |
| `copy.deepcopy(lst)` | Yes (deep) | Yes — independent |

See **Part 24** for shallow-copy bugs in nested API request/response objects.

---

## 7.2 Tuples

### Formal Definition

A **tuple** is an immutable, ordered sequence. Internally, it is a **fixed-size array** of pointers to objects — similar to a list but without the dynamic resizing machinery.

### Internal Structure

```c
// CPython's tuple structure (simplified)
typedef struct {
    PyObject_VAR_HEAD
    PyObject *ob_item[1];    // Fixed-size array of pointers (allocated at creation)
} PyTupleObject;
```

| Property | List | Tuple |
|---|---|---|
| Mutable | ✅ Yes | ❌ No |
| Dynamic resizing | ✅ Yes (over-allocates) | ❌ No (exact size) |
| Memory overhead | Higher (allocated > size) | Lower (exact fit) |
| Hashable | ❌ No | ✅ Yes (if all elements are hashable) |

### Memory Comparison

```python
import sys

lst = [1, 2, 3, 4, 5]
tpl = (1, 2, 3, 4, 5)

print(sys.getsizeof(lst))   # 104 bytes (includes over-allocation)
print(sys.getsizeof(tpl))   # 80 bytes (exact fit)
```

### ⚠️ Tuple Immutability — What It Really Means

> **❌ Wrong Mental Model**: "A tuple's contents can never change."
>
> **✅ Correct Mental Model**: "A tuple's **references** are fixed — you can't add, remove, or replace elements. But if a tuple contains a **mutable** object (like a list), that object CAN be modified."

```python
# Tuple containing a mutable list
t = (1, 2, [3, 4])
# t[0] = 10            # TypeError! Can't replace element
# t[2] = [5, 6]        # TypeError! Can't replace element

t[2].append(5)          # WORKS! The list itself is mutable
print(t)                # (1, 2, [3, 4, 5])

# The tuple's references are fixed, but the referenced object can change
```

### When to Use Tuples

| Use Case | Why Tuple |
|---|---|
| **Dictionary keys** | Tuples are hashable (if elements are) |
| **Function return values** | `return x, y` returns a tuple |
| **Named data records** | `("Alice", 30, "NYC")` — fixed structure |
| **Constants** | Communicate immutability intent |
| **Unpacking** | `x, y, z = my_tuple` |
| **Performance** | Slightly faster creation and iteration than lists |

### Named Tuples (`collections.namedtuple`)

#### Formal Definition

A **named tuple** is a factory-built **subclass of `tuple`** whose elements also have **field names** (attributes). You get tuple semantics — fixed length, ordered, indexable — plus readable access like `record.customer_id` instead of `record[2]`.

```python
from collections import namedtuple

# namedtuple(typename, field_names) → a NEW CLASS
OrderLine = namedtuple("OrderLine", ["order_id", "customer_id", "qty", "unit_price"])
```

| Property | Detail |
|----------|--------|
| **Base type** | `tuple` — `isinstance(x, tuple)` is `True` |
| **Mutability** | Immutable — cannot assign `line.qty = 5` |
| **Fields** | Fixed at class creation time |
| **Memory** | Similar to plain tuple (slightly more than tuple for field metadata) |
| **Hashable** | Yes, if every field value is hashable |

#### Mental Models

> 💡 **Initial intuition:**  
> "A named tuple is a mini-class without writing a class body."

> ⚠ **Wrong mental model:**  
> "A named tuple is a dictionary with attribute access."

> ✅ **Correct mental model:**  
> "It is still a **tuple** under the hood. Names are labels for positions `0..n-1`. `_asdict()` is a **view/conversion** for serialization — not the internal storage."

#### Why Not a Plain Tuple or Dict?

| Approach | Pros | Cons |
|----------|------|------|
| `("Alice", 1, 29.99)` | Lightweight | Positional — easy to mix up field order |
| `{"name": "Alice", "qty": 1}` | Flexible keys | Mutable; more memory; not hashable as a whole |
| **`namedtuple`** | Readable, immutable, tuple unpacking | Fixed schema; no validation logic |
| `@dataclass` (**Part 16**) | Methods, defaults, typing | Heavier; use when you need behavior |

#### Creating and Using Named Tuples

```python
from collections import namedtuple

OrderLine = namedtuple("OrderLine", ["order_id", "customer_id", "qty", "unit_price"])

line = OrderLine(1, 1, 2, 29.99)

# Attribute access (readable)
print(line.customer_id)     # 1

# Index access (still a tuple)
print(line[2])              # 2

# Unpacking (still a tuple)
oid, cid, qty, price = line

# Length, iteration, membership
print(len(line))            # 4
for field in line:
    print(field)

# Convert to dict for JSON/logging
print(line._asdict())
# {'order_id': 1, 'customer_id': 1, 'qty': 2, 'unit_price': 29.99}

# "Update" — returns NEW instance (original unchanged)
line2 = line._replace(qty=3)
print(line.qty, line2.qty)  # 2  3
```

#### Immutability Trap (Same as Tuple)

```python
Line = namedtuple("Line", ["items"])
row = Line(items=[1, 2])
row.items.append(3)   # Allowed — mutating the list INSIDE the tuple
# row.items = []      # AttributeError — cannot rebind the field
```

#### Worked Example: NexusMart Order Lines

> **Prerequisite:** Read **§7.4.1 NexusMart: Nested Collections** below (after dict basics) if `from nexusmart import ORDERS` feels like magic. That section explains how `ORDERS` is a **list of dicts** and how each field maps into `OrderLine`.

```python
from collections import namedtuple
from nexusmart import ORDERS

OrderLine = namedtuple("OrderLine", ["order_id", "customer_id", "qty", "unit_price", "status"])

lines = [
    OrderLine(o["order_id"], o["customer_id"], o["qty"], o["unit_price"], o["status"])
    for o in ORDERS
]

completed_total = sum(
    ln.qty * ln.unit_price
    for ln in lines
    if ln.status == "completed"
)
print(f"${completed_total:,.2f}")   # $1,809.96
```

#### Modern Alternative: `typing.NamedTuple`

```python
from typing import NamedTuple

class OrderLine(NamedTuple):
    order_id: int
    customer_id: int
    qty: int
    unit_price: float
    status: str

# Same usage as namedtuple factory; supports type checkers (mypy)
```

Use **`collections.namedtuple`** when you want a quick factory; use **`class OrderLine(NamedTuple)`** when you want field types documented (**Part 19**).

#### Common Mistakes

| Mistake | Fix |
|---------|-----|
| `namedtuple("OrderLine", "a b c")` typo in field string | Use list: `["a", "b", "c"]` |
| Expecting `line["qty"]` | Use `line.qty` or `line[2]` |
| Mutating fields | Use `_replace()` to build a new instance |
| Using namedtuple when you need methods/validation | Use `@dataclass` (**Part 16**) |

---

### `collections.deque` — Double-Ended Queue

#### Formal Definition

A **`deque`** (pronounced "deck") is a **mutable, ordered** sequence optimized for **O(1) append and pop at both ends**. It is implemented as a **doubly-linked list of blocks** in CPython — not a dynamic array like `list`.

| Operation | `list` | `deque` |
|-----------|--------|---------|
| `append` / `pop` at end | O(1)* | O(1) |
| `insert` / `pop` at front | O(n) | O(1) |
| Random access `d[i]` | O(1) | O(n) |
| Use as FIFO queue | ❌ avoid `pop(0)` | ✅ `popleft()` |

```python
from collections import deque

q = deque(maxlen=3)   # optional bounded ring buffer
q.append(1)
q.append(2)
q.appendleft(0)         # 0, 1, 2
q.popleft()             # 0 — O(1)
```

**Data engineering:** work queues, sliding windows, BFS-style processing, buffering stream batches.

---

## 7.3 Sets

### Formal Definition

A **set** is a mutable, unordered collection of **unique, hashable** elements. Internally, it is implemented as a **hash table** (similar to a dict but without values).

### Internal Structure: Hash Table

The set uses hashing to achieve O(1) average-case lookups:

1. **Hash the element**: `hash(element)` produces an integer
2. **Compute index**: `hash(element) % table_size` gives the slot
3. **Handle collisions**: Open addressing (probe to next slot)

### Complexity Analysis

| Operation | Average | Worst | Notes |
|---|---|---|---|
| `x in s` | **O(1)** | O(n) | Hash table lookup |
| `s.add(x)` | **O(1)** | O(n) | Hash + insert |
| `s.remove(x)` | **O(1)** | O(n) | Hash + remove |
| `s.discard(x)` | **O(1)** | O(n) | Like remove, no error if missing |
| `s1 \| s2` (union) | O(len(s1)+len(s2)) | — | Creates new set |
| `s1 & s2` (intersection) | O(min(len(s1),len(s2))) | — | Checks smaller set |
| `s1 - s2` (difference) | O(len(s1)) | — | Check each of s1 in s2 |

### `frozenset` — Immutable Set

#### Formal Definition

A **`frozenset`** is an **immutable** unordered collection of unique hashable elements. It supports read-only set operations (union, intersection, etc.) and is **hashable** — so it can be an element of another set or a dict key.

```python
active = frozenset({"completed", "pending"})
# active.add("cancelled")   # AttributeError — immutable

# Use as dict key or set element
rules = {frozenset({"US", "UK"}): "region_a"}
```

| Use `set` | Use `frozenset` |
|-----------|-----------------|
| Build/change membership over time | Fixed category vocabulary |
| Local deduplication | Keys grouping immutable categories |

---

### Hashability Requirement

```python
# Hashable types can be set elements
s = {1, 2.0, "hello", (1, 2), True, None, frozenset({3, 4})}

# Unhashable types CANNOT be set elements
# s = {[1, 2]}         # TypeError! Lists are not hashable
# s = {{1: 2}}         # TypeError! Dicts are not hashable
# s = {{1, 2}}         # TypeError! Sets are not hashable
```

### Set Operations (Mathematical)

```python
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

# Union (all elements from both)
a | b                    # {1, 2, 3, 4, 5, 6, 7, 8}
a.union(b)               # Same

# Intersection (common elements)
a & b                    # {4, 5}
a.intersection(b)        # Same

# Difference (in a but not in b)
a - b                    # {1, 2, 3}
a.difference(b)          # Same

# Symmetric Difference (in one but not both)
a ^ b                    # {1, 2, 3, 6, 7, 8}
a.symmetric_difference(b) # Same

# Subset / Superset
{1, 2} <= {1, 2, 3}     # True (subset)
{1, 2, 3} >= {1, 2}     # True (superset)
{1, 2} < {1, 2, 3}      # True (proper subset)
```

### Data Engineering Connections: Deduplication & Idempotency

```python
# Duplicate request IDs in a retry storm (client resent same POST twice)
raw_ids = [101, 102, 101, 103, 102, 104, 101]
unique_ids = list(set(raw_ids))    # order not preserved — fine for membership checks

# Preserve order while deduplicating (audit log replay)
def deduplicate_ordered(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

unique_ordered = deduplicate_ordered(raw_ids)  # [101, 102, 103, 104]

# dict.fromkeys preserves insertion order (Python 3.7+)
unique_ordered = list(dict.fromkeys(raw_ids))
```

**Production use:** idempotency keys, deduplicating webhook deliveries, tracking processed message IDs in a worker.

### Data Engineering Connections: Fast Lookups

```python
# Skip orders already persisted (load existing IDs once per batch job)
existing_ids = set(fetch_existing_order_ids_from_db())
new_orders = [o for o in incoming_orders if o["order_id"] not in existing_ids]

# Permission sets: roles granted vs roles required for an endpoint
user_roles = set(current_user["roles"])
required_roles = {"admin", "billing"}
has_access = bool(user_roles & required_roles)  # intersection non-empty?

# Compare two microservice caches / feature-flag cohorts
cohort_a = set(load_beta_users())
cohort_b = set(load_premium_users())
in_both = cohort_a & cohort_b
only_beta = cohort_a - cohort_b
```

**Why sets here:** O(1) membership after one-time load — critical when checking thousands of requests against a role or id allowlist.

---

## 7.4 Dictionaries

### Formal Definition

A **dict** is a mutable mapping of **unique, hashable keys** to arbitrary values. Since Python 3.7, dictionaries **maintain insertion order** (guaranteed by language specification).

### Internal Structure: Hash Table

```text
  Key          hash(key) % size      Entries Array (Open Addressing)
+--------+                         +---+-------+-----------+-------------+
| "name" |---------- (1) --------->| 0 |       |  <empty>  |   <empty>   |
+--------+                         | 1 |  h1   |  "name"   |   "Alice"   |
                                   | 2 |       |  <empty>  |   <empty>   |
+--------+                         | 3 |  h2   |   "age"   |     30      |
| "age"  |---------- (3) --------->| 4 |       |  <empty>  |   <empty>   |
+--------+                         | 5 |  h3   |  "city"   |    "NYC"    |
                                   | 6 |       |  <empty>  |   <empty>   |
+--------+                         | 7 |       |  <empty>  |   <empty>   |
| "city" |---------- (5) --------->+---+-------+-----------+-------------+
+--------+
```

Since Python 3.6, CPython uses a **compact dict** implementation with two arrays:

1. **Hash table (indices array)**: Maps hash → index into the entries array
2. **Entries array**: Stores `[hash, key, value]` tuples in insertion order

```python
d = {"name": "Alice", "age": 30, "city": "NYC"}

# Lookup process:
# 1. hash("name") → some integer
# 2. integer % table_size → index in hash table
# 3. hash table[index] → position in entries array
# 4. entries[position] → ("name", "Alice")
```

### Complexity Analysis

| Operation | Average | Worst | Notes |
|---|---|---|---|
| `d[key]` (lookup) | **O(1)** | O(n) | Hash table lookup |
| `d[key] = value` (insert) | **O(1)** | O(n) | Hash + insert |
| `del d[key]` (delete) | **O(1)** | O(n) | Hash + delete |
| `key in d` | **O(1)** | O(n) | Hash table lookup |
| `len(d)` | O(1) | O(1) | Stored attribute |
| Iteration | O(n) | O(n) | Over entries array (ordered) |

### Dict Operations

```python
# Creation
d = {"name": "Alice", "age": 30}
d = dict(name="Alice", age=30)
d = dict([("name", "Alice"), ("age", 30)])
d = dict.fromkeys(["a", "b", "c"], 0)    # {"a": 0, "b": 0, "c": 0}
d = {x: x**2 for x in range(5)}          # {0:0, 1:1, 2:4, 3:9, 4:16}

# Access
d["name"]                    # "Alice" (raises KeyError if missing)
d.get("name")                # "Alice" (returns None if missing)
d.get("salary", 0)           # 0 (custom default)

# Modification
d["name"] = "Bob"            # Update existing
d["salary"] = 75000          # Add new
d.update({"age": 31, "city": "NYC"})  # Merge
d |= {"age": 31, "city": "NYC"}       # Merge (Python 3.9+)
new_d = d | {"extra": True}           # Merge into new dict (Python 3.9+)

# Removal
del d["city"]                # Remove key (KeyError if missing)
value = d.pop("salary")     # Remove and return (KeyError if missing)
value = d.pop("salary", 0)  # Remove and return (default if missing)
last = d.popitem()           # Remove and return last inserted item
d.clear()                    # Remove all

# Views
d.keys()                     # dict_keys(['name', 'age'])
d.values()                   # dict_values(['Alice', 30])
d.items()                    # dict_items([('name', 'Alice'), ('age', 30)])

# setdefault — get value or set it if missing
d.setdefault("country", "US")  # Returns "US", sets it if "country" was missing
```

### ⚠️ Dict Mental Model: KeyError vs get()

```python
config = {"host": "localhost", "port": 5432}

# ❌ Crashes on missing key
db_name = config["database"]    # KeyError!

# ✅ Safe access with get()
db_name = config.get("database", "default_db")

# ✅ Check first
if "database" in config:
    db_name = config["database"]
```

### Merging Dictionaries

```python
# Method 1: update() — modifies in-place
d1 = {"a": 1, "b": 2}
d1.update({"b": 3, "c": 4})    # d1 = {"a": 1, "b": 3, "c": 4}

# Method 2: | operator (Python 3.9+) — creates new dict
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
merged = d1 | d2                 # {"a": 1, "b": 3, "c": 4}

# Method 3: ** unpacking
merged = {**d1, **d2}            # {"a": 1, "b": 3, "c": 4}
```

### 7.4.1 NexusMart: Nested Collections (Read Before `defaultdict` Examples)

Every hands-on example in this chapter — `defaultdict`, `Counter`, joins, and the capstone at the end — uses the same dataset from Part 0. It lives in `nexusmart.py` in your lab folder.

**If you skip this section, Part 7 will feel like it jumps straight to `namedtuple` and imports without showing how the data was built.** This section closes that gap.

#### What “nested” means here

NexusMart does **not** use a special Python type. It uses two built-ins you just studied:

| Piece | Python type | Role |
|-------|-------------|------|
| Whole table (`ORDERS`, `CUSTOMERS`, …) | `list` | Ordered collection of **rows** |
| One row | `dict` | One record: **column name → value** |

So **“list of dictionaries”** means: outer `list`, inner `dict`. Same shape as a JSON array of objects or rows from a CSV loaded into memory.

```
ORDERS  →  [  {row0}, {row1}, {row2}, ...  ]
                ↑       ↑
              dict    dict     keys = field names ("order_id", "qty", ...)
```

#### The three tables (canonical data)

Open `nexusmart.py` or run from the handbook directory:

```bash
python3 -c "from nexusmart import CUSTOMERS, PRODUCTS, ORDERS; print(len(CUSTOMERS), len(PRODUCTS), len(ORDERS))"
```

| Variable | Rows | Each row is a dict with keys (columns) |
|----------|------|----------------------------------------|
| `CUSTOMERS` | 5 | `id`, `name`, `email`, `country` |
| `PRODUCTS` | 4 | `id`, `name`, `category`, `price` |
| `ORDERS` | 5 | `order_id`, `customer_id`, `product_id`, `qty`, `unit_price`, `status` |

One order row (a single `dict`):

```python
{
    "order_id": 1,
    "customer_id": 1,
    "product_id": 101,
    "qty": 1,
    "unit_price": 1299.99,
    "status": "completed",
}
```

Canonical facts (exercises assume these — do not contradict them):

| Fact | Detail |
|------|--------|
| Customers with **no orders** | David (`id` 4), Eve (`id` 5) |
| Alice (`id` 1) | Orders 1, 2, 5 |
| Carol (`id` 3) | Order 4 only (`pending`) |
| Cancelled | `order_id` 5 |
| Line amount | `qty * unit_price` on each order row |

#### Mental models

> 💡 **Initial intuition:**  
> "`ORDERS` is like a spreadsheet: the **list** is all rows; each **dict** is one row; **keys** are column headers."

> ⚠ **Wrong mental model:**  
> "`from nexusmart import ORDERS` runs a database or builds rows at import time."

> ✅ **Correct mental model:**  
> "Import only **binds names** to objects that already exist. `ORDERS` was created when `nexusmart.py` was loaded — using **list and dict literals** (or `append`) written in that file."

#### How the nested structure is **created** (four ways)

**1. List of dict literals** (what `nexusmart.py` uses)

```python
ORDERS = [
    {"order_id": 1, "customer_id": 1, "product_id": 101, "qty": 1, "unit_price": 1299.99, "status": "completed"},
    {"order_id": 2, "customer_id": 1, "product_id": 102, "qty": 2, "unit_price": 29.99, "status": "completed"},
]
```

**2. Start empty, append one row at a time**

```python
ORDERS = []
ORDERS.append({
    "order_id": 3,
    "customer_id": 2,
    "product_id": 103,
    "qty": 1,
    "unit_price": 449.99,
    "status": "completed",
})
```

**3. Build rows in a loop** (same shape as reading a file line-by-line in **Part 14**)

```python
raw_rows = [
    (4, 3, 101, 1, 1299.99, "pending"),
    (5, 1, 104, 1, 49.99, "cancelled"),
]
ORDERS = []
for order_id, customer_id, product_id, qty, unit_price, status in raw_rows:
    ORDERS.append({
        "order_id": order_id,
        "customer_id": customer_id,
        "product_id": product_id,
        "qty": qty,
        "unit_price": unit_price,
        "status": status,
    })
```

**4. List comprehension** (compact; **Part 11** goes deeper)

```python
keys = ["order_id", "customer_id", "qty", "unit_price", "status"]
ORDERS = [
    dict(zip(keys, (1, 1, 1, 1299.99, "completed"))),
    dict(zip(keys, (2, 1, 2, 29.99, "completed"))),
]
```

In real data pipelines, rows often come from `request.json()` (list of dicts), ORM `.all()` serialized to JSON, or CSV uploads parsed into dicts — same **list-of-dict** shape.

#### How to **inspect** and **access** rows

Run in the REPL (from the folder containing `nexusmart.py`):

```python
from nexusmart import ORDERS, CUSTOMERS

# Types — confirm list → dict
print(type(ORDERS))           # <class 'list'>
print(type(ORDERS[0]))        # <class 'dict'>
print(ORDERS[0].keys())

# Index = row number (0-based)
first = ORDERS[0]
print(first["order_id"], first["status"])

# Loop = every row is one dict
for order in ORDERS:
    print(order["order_id"], order["qty"] * order["unit_price"])

# Safe access when key might be missing
print(order.get("discount", 0.0))
```

| Expression | Meaning |
|------------|---------|
| `ORDERS` | The whole table (list) |
| `ORDERS[i]` | Row `i` (one dict) |
| `ORDERS[i]["qty"]` | Column `qty` in row `i` |
| `for o in ORDERS:` | `o` is each row dict |
| `o["status"]` | Value in column `status` |

#### Lookup table: list of dicts → dict for O(1) joins

Scanning `CUSTOMERS` for every order is O(customers × orders). Build an **id → row** map once:

```python
from nexusmart import CUSTOMERS, ORDERS

customers_by_id = {c["id"]: c for c in CUSTOMERS}
# {1: {"id": 1, "name": "Alice Chen", ...}, 2: {...}, ...}

order = ORDERS[0]
customer = customers_by_id[order["customer_id"]]
print(customer["name"], order["qty"] * order["unit_price"])
```

This pattern is the pure-Python version of a SQL `JOIN` on `customer_id = id`. The capstone at the end of this chapter uses the same idea.

#### Shallow copy with list of dicts

A **list of dicts** is a nested structure: copying the list does **not** copy the dicts inside.

```python
import copy
from nexusmart import ORDERS

shallow = ORDERS.copy()       # new list, same dict objects inside
deep = copy.deepcopy(ORDERS)  # new list AND new dict per row

shallow[0]["qty"] = 999
print(ORDERS[0]["qty"])       # 999 — original row dict was shared!

deep[0]["qty"] = 1           # only affects deep copy if you deep-copied first
```

Use `copy.deepcopy` when you must mutate rows in a scratch copy without touching the canonical dataset.

#### From dict row → `namedtuple` (bridge to §7.2)

Later examples convert each order **dict** into an **`OrderLine` namedtuple** for readable fields (`.qty` instead of `["qty"]`):

```python
from collections import namedtuple
from nexusmart import ORDERS

OrderLine = namedtuple(
    "OrderLine",
    ["order_id", "customer_id", "qty", "unit_price", "status"],
)

# Positional: field order MUST match namedtuple field list
line = OrderLine(
    ORDERS[0]["order_id"],
    ORDERS[0]["customer_id"],
    ORDERS[0]["qty"],
    ORDERS[0]["unit_price"],
    ORDERS[0]["status"],
)

# All rows — list comprehension over the list of dicts
lines = [
    OrderLine(o["order_id"], o["customer_id"], o["qty"], o["unit_price"], o["status"])
    for o in ORDERS
]

# Equivalent: unpack dict keys as keyword arguments (field names must match)
line = OrderLine(**{k: ORDERS[0][k] for k in OrderLine._fields})
```

| Storage | Best for |
|---------|----------|
| `list` of `dict` | JSON/API/CSV shape, flexible keys, request payloads, ORM rows |
| `namedtuple` | Fixed schema, attribute access, immutable service-layer records |
| `@dataclass` (**Part 16**) | Validation, methods, defaults |

You do **not** replace `ORDERS` in `nexusmart.py` with namedtuples in exercises unless asked — you **transform** at read time.

#### Mini-drill (do this once in the REPL)

```python
from collections import Counter, defaultdict
from nexusmart import CUSTOMERS, ORDERS

# 1) How many orders?
assert len(ORDERS) == 5

# 2) First row keys
assert "order_id" in ORDERS[0]

# 3) Group by status (defaultdict preview)
by_status = defaultdict(list)
for o in ORDERS:
    by_status[o["status"]].append(o)
assert len(by_status["completed"]) == 3

# 4) Count statuses (Counter preview)
assert Counter(o["status"] for o in ORDERS)["pending"] == 1

# 5) Customer ids with at least one order
order_customer_ids = {o["customer_id"] for o in ORDERS}
all_customer_ids = {c["id"] for c in CUSTOMERS}
no_orders = all_customer_ids - order_customer_ids
assert no_orders == {4, 5}
```

If all assertions pass, you understand the shape every NexusMart example in this chapter assumes.

---

### `defaultdict` — Dict With Automatic Defaults

#### Formal Definition

A **`defaultdict`** is a subclass of `dict` that calls a **factory function** to supply a default value when you access a **missing key** — instead of raising `KeyError`.

```python
from collections import defaultdict

counts = defaultdict(int)      # factory: int → 0
groups = defaultdict(list)     # factory: list → []
```

#### Mental Models

> ⚠ **Wrong:** "`defaultdict` creates all keys upfront."  
> ✅ **Correct:** "Keys are created **lazily** on first access — `counts['new_key']` inserts `new_key` with default value."

```python
# Counting — no KeyError on first sighting
word_counts = defaultdict(int)
for word in words:
    word_counts[word] += 1

# Grouping records by key
from nexusmart import ORDERS
by_status = defaultdict(list)
for order in ORDERS:
    by_status[order["status"]].append(order)

# Custom factory (use lambda for parameterized defaults)
by_customer = defaultdict(lambda: {"total": 0.0, "count": 0})
```

| Pattern | Factory | Typical use |
|---------|---------|-------------|
| Counting | `int` | `d[k] += 1` |
| Grouping | `list` | `d[k].append(item)` |
| Nested structure | `lambda: defaultdict(...)` | Multi-level grouping |

**Caution:** `defaultdict` will create a key even if you only **read** to check existence. Use normal `dict` + `.get()` when you must not insert keys accidentally.

---

### `Counter` — Multiset / Frequency Map

#### Formal Definition

A **`Counter`** is a `dict` subclass specialized for **counting hashable objects**. Keys are elements; values are integer counts (missing key ⇒ count `0`).

```python
from collections import Counter

counts = Counter(["apple", "banana", "apple"])
print(counts["apple"])          # 2
print(counts["mango"])          # 0 — no KeyError
print(counts.most_common(1))    # [('apple', 2)]
```

#### Mental Models

> 💡 **Initial intuition:** "A histogram in one object."

> ✅ **Correct:** "Counters support **arithmetic** (`+`, `-`, `&`, `|`) as multiset math — useful for comparing file fingerprints or category distributions between runs."

```python
# NexusMart: orders per status
from nexusmart import ORDERS

status_counts = Counter(o["status"] for o in ORDERS)
print(status_counts)            # Counter({'completed': 3, 'pending': 1, 'cancelled': 1})

# Compare two snapshots (conceptual)
run_a = Counter(...)
run_b = Counter(...)
only_in_b = run_b - run_a
```

| Method | Purpose |
|--------|---------|
| `most_common(n)` | Top n `(element, count)` pairs |
| `elements()` | Iterator repeating each key by count |
| `total()` | Sum of all counts (3.10+) |
| `+`, `-` | Add/subtract counts |

**Data Engineering use:** HTTP status histograms, error-code counters, rate-limit bucket counts, endpoint hit metrics.

### Data Engineering Connections: Dictionary Patterns

```python
# O(1) lookup table — avoid scanning a list per request
users_by_id = {user["id"]: user for user in users_list}
user = users_by_id.get(target_id)    # O(1) lookup

# Request body validation (required JSON fields)
required_fields = {"name", "email", "age"}
record_fields = set(record.keys())
missing = required_fields - record_fields
if missing:
    raise ValueError(f"Missing fields: {missing}")

# Normalizing API input before persistence
def normalize_user_payload(raw):
    return {
        "full_name": f"{raw['first_name']} {raw['last_name']}",
        "email": raw["email"].lower(),
        "age_group": "adult" if raw["age"] >= 18 else "minor",
    }

# Aggregating metrics in memory before flush to Redis/DB
from collections import defaultdict
revenue_by_region = defaultdict(float)
for sale in sales_data:
    revenue_by_region[sale["region"]] += sale["amount"]
```

---

## Performance Comparison

| Operation | List | Tuple | Set | Dict |
|---|---|---|---|---|
| Create | `[1,2,3]` | `(1,2,3)` | `{1,2,3}` | `{"a":1}` |
| Index/Key lookup | O(1) | O(1) | N/A | O(1) |
| Search (`in`) | **O(n)** | **O(n)** | **O(1)** | **O(1)** |
| Append/Add | O(1)* | N/A | O(1)* | O(1)* |
| Insert at beginning | **O(n)** | N/A | N/A | N/A |
| Delete | O(n) | N/A | O(1)* | O(1)* |
| Sort | O(n log n) | N/A | N/A | N/A |
| Memory | Medium | **Low** | High | High |

*Amortized

### When to Use What

| Need | Use | Why |
|---|---|---|
| Ordered, mutable sequence | `list` | Dynamic array, fast append |
| Fixed, immutable record | `tuple` | Lightweight, hashable |
| Fast membership testing | `set` | O(1) hash table lookup |
| Key-value mapping | `dict` | O(1) hash table lookup |
| Deduplication | `set` | Unique by definition |
| Counting | `Counter` | Purpose-built for counting |
| Grouping | `defaultdict(list)` | Auto-creates missing keys |
| Queue (FIFO) | `deque` | O(1) operations at both ends |

---

## Summary

| Collection | Key Insight |
|---|---|
| **List** | Dynamic array of pointers; O(1) append, O(n) insert at front |
| **Tuple** | Fixed array; lighter than list, hashable, use for fixed data |
| **Set** | Hash table; O(1) membership testing, no duplicates |
| **Dict** | Hash table; O(1) key lookup, insertion-ordered since 3.7 |

## Worked Example: Revenue by Customer (NexusMart)

Use data from Part 0 (`CUSTOMERS`, `ORDERS`).

### Goal

Total **completed** order line revenue per customer name.

### Code

```python
from nexusmart import CUSTOMERS, ORDERS

customers_by_id = {c["id"]: c for c in CUSTOMERS}
revenue_by_name = {}

for order in ORDERS:
    if order["status"] != "completed":
        continue
    cid = order["customer_id"]
    name = customers_by_id[cid]["name"]
    line_total = order["qty"] * order["unit_price"]
    revenue_by_name[name] = revenue_by_name.get(name, 0.0) + line_total

for name, total in sorted(revenue_by_name.items(), key=lambda x: -x[1]):
    print(f"{name}: ${total:,.2f}")
```

### Execution Trace (first two completed orders)

```
Order 1: Alice, 1 * 1299.99 → revenue_by_name["Alice Chen"] = 1299.99
Order 2: Alice, 2 * 29.99   → revenue_by_name["Alice Chen"] = 1359.97
Order 3: Bob,   1 * 449.99  → revenue_by_name["Bob Singh"] = 449.99
(Skip order 4 — pending; skip order 5 — cancelled)
```

### Output

```
Alice Chen: $1,359.97
Bob Singh: $449.99
```

### Step-by-Step Explanation

1. **Dict comprehension** builds O(1) lookup `customers_by_id`.  
2. **`get(name, 0.0)`** avoids KeyError when first seeing a customer.  
3. **Filter in loop** — only `completed` rows count (control flow preview from **Part 8**).  
4. David and Eve never appear — they have no orders in `ORDERS`.  

---

## Practice Problems

1. Build `orders_by_customer_id` as `defaultdict(list)` grouping all NexusMart orders.  
2. Return a **set** of `product_id` values ordered by Alice.  
3. Find **customers with no orders** using set difference on ids.  
4. Deep-copy a list of lists; mutate inner list; prove original unchanged.  
5. Explain why `[].append(1)` returns `None` and fix code that assigns its result.  
6. Create `OrderLine` namedtuple from each NexusMart order; sum completed line totals via `.qty` and `.unit_price`.  

---

## Interview Questions

**Beginner:** List vs tuple — when use each? — Mutable ordered vs immutable fixed; tuple hashable if elements hashable.  

**Intermediate:** Why is `x in my_list` slow but `x in my_set` fast? — O(n) scan vs O(1) hash lookup.  

**Advanced:** Shallow vs deep copy with nested dicts in a list? — `.copy()` shares inner dicts; `copy.deepcopy` for full independence.  

---

## Data Engineering Connections

Collections are the vocabulary of data engineering systems:

- **`dict`**: JSON request/response bodies, config objects, in-memory caches keyed by id, ORM row maps.
- **`set`**: role/permission checks, idempotency tracking, duplicate detection, feature-flag cohorts.
- **`list`**: ordered query results, batch inserts, middleware stacks, event queues (prefer `deque` for FIFO).
- **`defaultdict`**: grouping events by `user_id` before bulk write; auto-vivifying nested structures in serializers.
- **`Counter`**: metrics and profiling (status codes, error types) without a full observability stack yet.
- **`namedtuple` / dataclass`**: stable service-layer records between handler and repository.

Choosing the wrong structure (list scan vs dict lookup) is one of the easiest ways to turn an API from milliseconds into seconds under load.

---

## Data Engineering Interview Perspective

### Beginner

**Q:** When would you use a `set` instead of a `list` in a data engineering service?

**Expected answer:** When you need fast membership testing (`x in s`) or deduplication. Lists are O(n) for `in`; sets are O(1) average.

**Follow-up:** Does order matter? If yes, how do you dedupe while preserving order?

### Intermediate

**Q:** You shallow-copy a list of dicts representing cached API responses and mutate one inner dict. What breaks?

**Expected answer:** Shallow copy shares inner dict objects. Mutation affects the original cache — other requests see stale/wrong data. Need `deepcopy` or immutable records.

**Production trade-off:** deepcopy is safer but slower; prefer immutable dataclasses or copy-on-write patterns in hot paths.

### Advanced

**Q:** Why are dict keys required to be hashable? Give a data engineering example where using a list as a key fails.

**Expected answer:** Dicts use hash tables; keys must be hashable and immutable enough for stable hashes. Example: using `[tenant_id, user_id]` as key fails — use `tuple` or a composite string key `f"{tenant_id}:{user_id}"`.

---

## Production Notes

- Use **`set`** for membership filters on large id lists loaded once per worker startup.
- Use **`deque`** for FIFO work queues — never `list.pop(0)` in request hot paths.
- **`dict.get`** / **`setdefault`** for sparse aggregations in streaming handlers (flush periodically).
- **Shallow copy of nested dicts** in module-level caches causes cross-request data leaks — code review red flag.
- Document **canonical sort order** when serializing dicts to JSON for stable API responses and ETags.
- **`frozenset`** for immutable permission sets shared across threads without accidental mutation.

---

## Future Relevance

| Tool | Collections connection |
|------|------------------------|
| **FastAPI** | Request body → `dict`; Pydantic models wrap validated dicts into typed objects |
| **Django** | QuerySet → list of model instances; `values()` → list of dicts |
| **PostgreSQL** | Rows map naturally to dicts; composite keys often become tuple keys or string slugs |
| **Redis** | `HGETALL` → dict; `SADD`/`SISMEMBER` → set semantics for sessions and rate limits |
| **Dockerized apps** | Config from env vars often merged into nested dicts — understand aliasing when overriding |

---

## Professional Notes

- Use **`set`** for membership filters on large id lists loaded once.  
- Use **`deque`** for FIFO queues — never `list.pop(0)` in hot paths.  
- **`dict.get`** / **`setdefault`** for sparse aggregations in streaming handlers.  
- Document **canonical sort order** when converting dicts to API responses.  

---

## What's Next

**Part 8: Control Flow** — truthiness, guard clauses, and `match-case` for routing API events and validation branches.

---

## Revision Checklist

- [ ] Can you explain list's internal dynamic array structure?
- [ ] Can you explain why `append()` is O(1) amortized but `insert(0, x)` is O(n)?
- [ ] Can you explain why `append()` returns `None`?
- [ ] Can you explain the difference between shallow and deep copy?
- [ ] Can you explain tuple immutability with a mutable element inside?
- [ ] Can you explain what makes an object hashable?
- [ ] Can you explain how hash tables achieve O(1) lookups?
- [ ] Can you explain what a named tuple is and how it differs from dict and `@dataclass`?
- [ ] Can you use `_replace()` and `_asdict()` on named tuples?
- [ ] Can you explain when to use `frozenset` vs `set`?
- [ ] Can you use `defaultdict`, `Counter`, and `deque` appropriately?
- [ ] Can you use set operations (union, intersection, difference) for data analysis?
- [ ] Can you design efficient lookup tables using dictionaries?
- [ ] Can you explain NexusMart as a **list of dicts** and create a two-row `ORDERS` table yourself?
- [ ] Can you access `ORDERS[i]["qty"]` and loop `for o in ORDERS` without confusion?
- [ ] Can you build `customers_by_id = {c["id"]: c for c in CUSTOMERS}` and use it in a join?
- [ ] Can you explain why `ORDERS.copy()` does not isolate row dicts from mutation?

---




# Part 8: Control Flow

> **After Part 7** you can store and look up data. Here you **branch** — decide which code runs based on conditions, route API events, and keep service logic flat and readable.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Truthy and falsy values | 4 |
| `and` / `or` short-circuit (return operands) | 5 |
| Dict/list access; `in` on collections | 7 |

**Not in this chapter:** `for` / `while` loops (**9**), exception handling (**13**), pattern matching on custom classes beyond basics.

---

## Learning Objectives

1. Write **`if` / `elif` / `else`** using Pythonic truthiness checks  
2. Apply **guard clauses** instead of deep nesting in ETL functions  
3. Use **short-circuit** evaluation for safe navigation on nested dicts  
4. Route structured records with **`match-case`** (Python 3.10+)  
5. Classify NexusMart orders by `status` and validate amounts before load  

---

## 8.1 Conditional Statements

### Formal Definition

**Conditional statements** evaluate expressions as booleans and execute exactly one corresponding block. Python uses **indentation** (four spaces by convention) to define blocks — not braces.

### Mental Models

> 💡 **Initial intuition:**  
> "If the condition is true, run this block."

> ⚠ **Wrong mental model:**  
> "`if` only accepts `True` or `False` — I must write `if x == True`."

> ✅ **Correct mental model:**  
> "`if` calls **`bool()`** on the expression. Any object can be truthy or falsy. Write `if items:` not `if len(items) > 0:` unless you specifically need to distinguish empty from `None`."

### Syntax

```python
if condition:
    # Runs when condition is truthy
    pass
elif other_condition:
    # Runs when previous branches were falsy and this is truthy
    pass
else:
    # Runs when all above were falsy
    pass
```

---

## 8.2 Truthy and Falsy Values

### Complete Falsy Table

| Falsy | Truthy (examples) |
|-------|-------------------|
| `False` | `True` |
| `0`, `0.0`, `0j` | Any other number |
| `""`, `b""` | Non-empty str/bytes |
| `[]`, `()`, `{}`, `set()` | Non-empty collections |
| `range(0)` | `range(1)`, `range(10)` |
| `None` | Most other objects |
| `__bool__` → False | `__bool__` → True |
| `__len__` → 0 | `__len__` > 0 |

```python
# Pythonic checks
if users:
    process(users)

if not errors:
    commit()

if name:                    # False for None AND ""
    greet(name)

# Explicit None check (different from falsy!)
if value is not None:       # 0 and "" are allowed
    use(value)
```

### Worked Example: Validate NexusMart Order Before Load

#### Input

```python
order = {"order_id": 2, "customer_id": 1, "qty": 2, "unit_price": 29.99, "status": "completed"}
```

#### Code

```python
def validate_order(order):
    if order is None:
        return False, "missing order"
    if not isinstance(order.get("qty"), int) or order["qty"] <= 0:
        return False, "invalid qty"
    if not isinstance(order.get("unit_price"), (int, float)) or order["unit_price"] < 0:
        return False, "invalid unit_price"
    if order.get("status") not in ("completed", "pending", "cancelled"):
        return False, "unknown status"
    return True, None

ok, err = validate_order(order)
```

#### Execution Trace

```
order is None? → False
qty int and > 0? → 2 > 0 → True
unit_price numeric and >= 0? → True
status in allowed set? → "completed" → True
return (True, None)
```

#### Output

```python
ok is True
err is None
```

---

## 8.3 Short-Circuit Evaluation in Conditions

### Formal Definition

For `A and B`, if `A` is falsy, **`B` is not evaluated**. For `A or B`, if `A` is truthy, **`B` is not evaluated**.

### Mental Models

> ⚠ **Wrong:** "`and` always returns True or False."  
> ✅ **Correct:** "`and` / `or` return **operands** (see Part 5). In `if`, only truthiness matters."

```python
# Safe nested access — never calls .get if data is falsy
if data and data.get("batch") and data["batch"].get("id"):
    process_batch(data["batch"]["id"])

# Default with or — beware: 0 is falsy!
count = user_count or 10          # BUG if 0 is valid
count = user_count if user_count is not None else 10

# Chained comparisons (no and needed)
if 0 < amount < 1_000_000:
    accept(amount)
```

---

## 8.4 Guard Clauses (Early Returns)

### Why Guard Clauses Matter in Pipelines

Data engineering functions receive **dirty input**. Nested `if` trees hide the happy path. **Guard clauses** validate and return early so the main logic stays flat.

### Worked Example: Process Order (Refactor)

#### ❌ Deep nesting

```python
def process_order(order):
    if order is not None:
        if order["status"] == "completed":
            if order["qty"] > 0:
                return order["qty"] * order["unit_price"]
    return None
```

#### ✅ Guard clauses

```python
def process_order(order):
    if order is None:
        return None
    if order["status"] != "completed":
        return None
    if order["qty"] <= 0:
        return None
    return order["qty"] * order["unit_price"]
```

#### Execution Trace (`order` = cancelled order 5)

```
order is None? → False
status != "completed"? → "cancelled" → True → return None immediately
(line total never computed)
```

---

## 8.5 `match-case` (Python 3.10+)

### Formal Definition

**Structural pattern matching** compares a value against **patterns** — literals, sequences, mappings, and class patterns — and runs the first matching `case` block.

### Mental Models

> 💡 **Initial intuition:** "Switch on steroids."

> ⚠ **Wrong:** "`match` is just `if/elif` with different syntax — always use it."

> ✅ **Correct:** "Use `match` when you **destructure** dicts/tuples and route on **shape + values**. Use `if/elif` for simple numeric/string comparisons."

### Basic Routing

```python
def handle_command(command: str) -> str:
    match command:
        case "quit":
            return "Exiting..."
        case "help":
            return "Commands: quit, help, status"
        case "status":
            return "System OK"
        case _:                    # wildcard
            return f"Unknown: {command}"
```

### Dict Patterns (Pipeline Events)

```python
def route_event(event: dict) -> str:
    match event:
        case {"event": "file_arrived", "path": str(path), "format": "csv"}:
            return f"ingest_csv:{path}"
        case {"event": "file_arrived", "path": str(path), "format": "json"}:
            return f"ingest_json:{path}"
        case {"event": "error", "severity": "critical", "message": str(msg)}:
            return f"page_oncall:{msg}"
        case {"event": "error", "message": str(msg)}:
            return f"log_error:{msg}"
        case {"event": "heartbeat"}:
            return "touch_health_check"
        case _:
            return f"unhandled:{event}"
```

### Worked Example: NexusMart Order Status

#### Input

```python
orders = [
    {"order_id": 1, "status": "completed", "qty": 1, "unit_price": 1299.99},
    {"order_id": 4, "status": "pending", "qty": 1, "unit_price": 1299.99},
    {"order_id": 5, "status": "cancelled", "qty": 1, "unit_price": 49.99},
]
```

#### Code

```python
def classify_order(order: dict) -> str:
    match order:
        case {"status": "completed", "qty": qty, "unit_price": price} if qty * price > 1000:
            return "high_value_completed"
        case {"status": "completed"}:
            return "completed"
        case {"status": "pending"}:
            return "awaiting_fulfillment"
        case {"status": "cancelled"}:
            return "excluded_from_revenue"
        case _:
            return "unknown"

for o in orders:
    print(o["order_id"], classify_order(o))
```

#### Output

```
1 high_value_completed
4 awaiting_fulfillment
5 excluded_from_revenue
```

### Sequence Patterns

```python
def describe_point(point):
    match point:
        case (0, 0):
            return "origin"
        case (x, 0):
            return f"on x-axis at {x}"
        case (0, y):
            return f"on y-axis at {y}"
        case (x, y):
            return f"point ({x}, {y})"
```

---

## 8.6 Conditional Expressions (Ternary)

### Syntax

```python
status = "active" if user.verified else "pending"
amount = float(raw) if raw else 0.0
label = value.strip() if isinstance(value, str) else str(value)
```

Use for **simple** one-line choices. For multiple branches, prefer `if/elif` or `match`.

---

## 8.7 Combining Control Flow with Collections (Preview)

You will use loops in **Part 9**; control flow often filters inside them:

```python
completed_revenue = 0.0
for order in ORDERS:
    if order["status"] != "completed":
        continue
    completed_revenue += order["qty"] * order["unit_price"]
```

`continue` skips to the next iteration; `break` exits the loop; `for-else` runs `else` only if no `break` occurred (**Part 9**).

---

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| `if x == True` | Use `if x:` or `if x is True` only when required |
| `if len(items) > 0` | Use `if items:` |
| `or` for defaults when `0` is valid | Use `if x is not None` |
| Deep nesting in validators | Guard clauses + early return |
| `match` without `_` case | Always handle fall-through for unexpected shapes |

---

## Key Takeaways

1. **`if`** tests truthiness — know all falsy values.  
2. **Short-circuit** enables safe `if data and data.get("k")`.  
3. **Guard clauses** keep ETL functions readable.  
4. **`match-case`** destructures dicts/events cleanly (3.10+).  
5. **`is not None`** differs from **falsy** checks.  

---

## Revision Checklist

- [ ] List all falsy values without looking  
- [ ] Refactor a nested 4-level `if` into guard clauses  
- [ ] Write a `match` that routes three NexusMart order statuses  
- [ ] Explain when `if value is not None` beats `if value`  
- [ ] Use chained comparison `18 <= age < 65`  

---

## Practice Problems

1. Write `is_valid_email(s)` using truthiness and `in` for `@`.  
2. Classify NexusMart customers as `has_orders` / `no_orders` using only control flow (no sets yet).  
3. Refactor a 30-line nested validator into guard clauses (< 15 lines).  
4. `match` on `{"severity": "warning"|"error", "code": int}` — route to log levels.  
5. Fix: `threshold = config.get("min") or 100` when `min` can be `0`.  

---

## Interview Questions

**Beginner:** Difference between `if not x` and `if x is None`? — First any falsy; second only None.  

**Intermediate:** What is short-circuit evaluation? Give a safe dict access example.  

**Advanced:** When prefer `match` over `if/elif`? — Destructuring dicts/tuples; multiple shapes; readability for event routers.  

---

## Professional Notes

- Validate at **boundaries** (file read, API response) with guards; trust less downstream.  
- Prefer **explicit** status enums/strings over magic numbers in pipelines.  
- Log **why** a record was skipped when guard clauses reject it.  
- Keep **happy path** at the bottom of the function after guards.  

---

## What's Next

**Part 9: Loops and Iteration** — `for`, `enumerate`, `zip`, batch processing, and the iterator protocol behind every loop.

---




# Part 9: Loops and Iteration (Deep Understanding Edition)

> In real programs (and especially in data work) you rarely do something once.
> You **repeat**: for every row, for every file line, for every API page, for every batch.
>
> This chapter teaches loops as *a way of thinking*, not just syntax.

---

## Prerequisites

You’ll be most comfortable here if you already know:

- **Collections**: list, dict, string, set (Part 7)
- **Branching**: `if`, truthiness, basic `continue` intuition (Part 8)
- **Membership**: what `x in y` means (Part 5)

**Not in this chapter**: writing your own generator functions and custom iterator classes (Part 12), async iteration.

---

## Learning Objectives

By the end you should be able to:

- Explain what Python *actually does* when it sees `for x in iterable`
- Predict loop behavior by mentally tracing state changes
- Use `enumerate`, `zip`, and `range` for the right reasons (not “because it works”)
- Avoid classic iteration bugs (especially: mutating a list while iterating)
- Apply loops to data engineering patterns: file streaming, bulk DB inserts, parallel API field joins, progress logging

---

## 9.1 Iteration Fundamentals: “Iterable”, “Iterator”, and the `for` Loop

### 1. Intuition First

Loops exist because doing the same thing repeatedly by copy-pasting code is fragile and impossible to scale.

- **Why this concept exists**: You want to apply the same operation to many items (rows, characters, records, files).
- **What problem it solves**: “Do this once” becomes “do this for every element” without manual repetition.
- **When you need it**: Anytime you process a dataset, scan logs, validate records, or aggregate metrics.
- **A simple analogy**: An iterable is a **playlist**. An iterator is the **player** that knows the “current song” and can go “next”.

The key idea: `for` is not “a special list loop”. It is Python’s universal way to consume *any* iterable source.

---

### 2. Formal Definition

- An **iterable** is an object that can produce an **iterator** via `iter(obj)`.
- An **iterator** is an object that produces items one at a time via `next(it)` and signals “no more items” by raising `StopIteration`.
- A `for` loop repeatedly calls `next()` on an iterator and stops when `StopIteration` occurs.

---

### 3. Mental Model (What’s happening internally)

Think of a `for` loop as three pieces:

1. **Get an iterator**: Python asks your object: “give me something that knows how to produce items one by one”.
2. **Pull items**: Python repeatedly asks for the “next item”.
3. **Stop cleanly**: the iterator eventually says “I’m done” by raising `StopIteration`.

This is why `for` works for many sources:

- **Lists**: store all items in memory; iterator walks by index internally.
- **Strings**: store characters; iterator walks by index.
- **Dictionaries**: iterator produces keys by default (a design choice).
- **Files**: iterator reads one line at a time (streaming; not loading the whole file).

Important: `for` does **not** depend on `len()` and does **not** require indexing.

---

### 4. Step-by-Step Execution Trace

Consider a small list:

```python
nums = [10, 20, 30]
for x in nums:
    print(x)
```

What Python does conceptually:

**Setup (before iteration begins)**

- Python evaluates `nums` (it is a list object).
- Python creates an iterator: `_it = iter(nums)`.
- The iterator’s “cursor” is conceptually at **position 0**.

**Iteration 1**

- Python calls `next(_it)` → returns `10`.
- Binds `x = 10`.
- Runs body: `print(10)`.
- Iterator cursor moves to **position 1**.

**Iteration 2**

- `next(_it)` → returns `20`.
- `x = 20`.
- `print(20)`.
- Cursor moves to **position 2**.

**Iteration 3**

- `next(_it)` → returns `30`.
- `x = 30`.
- `print(30)`.
- Cursor moves to **position 3**.

**Iteration 4**

- `next(_it)` → raises `StopIteration`.
- Python catches it internally and ends the loop.

**State of variables**

- `nums` still references the original list `[10, 20, 30]`.
- `x` is still defined after the loop and equals the last value (`30`).
- `_it` is “exhausted” (it will keep raising `StopIteration`).

**Current memory/reference picture (conceptual)**

- `nums` → list object (stores three integers)
- `_it` → iterator object (references the list + current cursor position)

---

### 5. Code Example (only now show code) + explain every line

```python
config = {"host": "localhost", "port": 5432, "db": "analytics"}

for key in config:
    print(key, "=>", config[key])
```

Line-by-line:

- `config = {...}` creates a dictionary with three key/value pairs.
- `for key in config:` asks the dict for an iterator. **By default, iterating a dict yields keys**.
- On each iteration, Python binds the next key to `key`.
- `config[key]` looks up the value for that key and prints the pair.

If you want keys *and* values explicitly:

```python
for key, value in config.items():
    print(key, "=>", value)
```

Line-by-line:

- `config.items()` returns a view that iterates over `(key, value)` pairs.
- `for key, value in ...:` uses tuple unpacking: each produced pair is split into two variables.

---

### 6. Common Mistakes

#### Mistake: thinking `for` means “counting”

Beginners often assume `for` means “do something N times” and then force everything into indexes.

- **Why the mistake happens**: other languages teach loops as “index loops” first.
- **What Python is actually doing**: Python is consuming an iterator; indexing is optional.

Better mental habit:

- If you want **items**: loop over items.
- If you want **(index, item)**: use `enumerate`.
- If you want **parallel items**: use `zip`.
- If you want **a numeric sequence**: use `range`.

#### Mistake: expecting loop variables to “disappear”

In Python, the loop variable remains defined after the loop.

- **Why the mistake happens**: in some languages loop variables are block-scoped.
- **What Python is actually doing**: Python assigns into the current scope; the name keeps its last bound value.

---

### 7. Interview Perspective

#### Beginner Interview Question

What’s the difference between an *iterable* and an *iterator*?

#### Intermediate Interview Question

What does Python do internally for `for x in iterable:`?

#### Expected Answer

- An iterable can produce an iterator with `iter()`.
- An iterator yields items via `next()` and ends by raising `StopIteration`.
- `for` calls `iter()` once, then repeatedly calls `next()` until `StopIteration`.

---

### 8. Data Engineering Connections

Iteration is the backbone of data engineering I/O:

- **Streaming file reads**: `for line in file` reads one line at a time (memory efficient).
- **Request/body parsing**: convert raw strings into structured dicts for validation.
- **Batch processing**: group records into chunks for bulk DB inserts or queue publishes.
- **ORM/query iteration**: even with frameworks, you reason about “process each row/event”.

Production lesson: when payloads are large, iteration style matters (streaming iterators vs materialized lists).

---

### 9. Knowledge Check

1. Why can `for` loop over a file without loading the entire file into memory?
2. Why does a `for` loop not need `len()` to work?
3. What does `StopIteration` *mean*, and who raises it?
4. Why do dictionaries yield keys by default when you iterate them?
5. If an iterator is exhausted, what happens if you keep calling `next()`?

---

## 9.2 `while` Loops: Repeating Until a Condition Changes

### 1. Intuition First

Sometimes you don’t have a fixed “collection of items”.
You have a process that continues until something becomes true:

- keep retrying until success
- keep reading until EOF
- keep polling until a job is complete
- keep consuming batches until the source is empty

**Analogy**: “Keep stirring the soup **while** it’s still too thick.”

---

### 2. Formal Definition

A `while` loop repeatedly executes its body as long as its condition evaluates to truthy. The condition is checked **before every iteration**.

---

### 3. Mental Model

Think of `while` as:

1. Evaluate condition.
2. If falsey → stop.
3. If truthy → run body.
4. Go back to step 1.

The danger is simple: if the condition never becomes falsey (or you never `break`), you get an infinite loop.

---

### 4. Step-by-Step Execution Trace

```python
count = 0
while count < 3:
    count = count + 1
```

**Before loop**: `count = 0`

**Check 1**: `0 < 3` → `True` → enter loop  
**Iteration 1**: `count = 1`

**Check 2**: `1 < 3` → `True`  
**Iteration 2**: `count = 2`

**Check 3**: `2 < 3` → `True`  
**Iteration 3**: `count = 3`

**Check 4**: `3 < 3` → `False` → exit loop

Key insight: the loop stops because the condition changes due to state updates in the body.

---

### 5. Code Example + explain every line

Sentinel-driven loop (common in ingestion):

```python
while True:
    batch = fetch_next_batch()
    if batch is None:
        break
    process(batch)
```

Line-by-line:

- `while True:` starts an intentional infinite loop.
- `batch = fetch_next_batch()` asks the source for more data.
- `if batch is None:` checks the **sentinel value** meaning “no more data”.
- `break` exits the loop immediately.
- `process(batch)` runs only when `batch` is real data.

---

### 6. Common Mistakes

#### Mistake: forgetting to change state

- **Why the mistake happens**: you write the condition but forget to update the variable that affects it.
- **What Python is actually doing**: checking the same truthy condition forever.

#### Mistake: using `while` when a `for` is clearer

- **Why the mistake happens**: “I know `while`, so I use it everywhere”.
- **What Python is actually doing**: you’re manually re-implementing iterator consumption.

If you have an iterable (list, file, generator), a `for` loop is usually clearer and less error-prone.

---

### 7. Interview Perspective

#### Beginner Interview Question

When would you choose `while` instead of `for`?

#### Intermediate Interview Question

What are two common patterns to stop a `while` loop safely?

#### Expected Answer

- Choose `while` when the number of iterations is unknown and depends on runtime conditions.
- Stop safely by making the condition eventually false (state update) or using `break` with a clear sentinel/termination check.

---

### 8. Data Engineering Connections

`while` appears frequently in production ingestion:

- **Pagination**: keep requesting API pages until “next_page” is missing.
- **Batch pulls**: keep reading from queues until empty (or time budget).
- **Retry loops**: retry with backoff until success or max attempts.

---

### 9. Knowledge Check

1. Why is `while True: ... break` sometimes clearer than a complex while-condition?
2. What makes a `while` loop “infinite”, conceptually?
3. Why is state update inside the loop body usually necessary?
4. What is a sentinel value, and why is `None` commonly used as one?

---

## 9.3 Loop Control: `break`, `continue`, and `pass`

### 1. Intuition First

Real data is messy:

- you might want to stop early when you find what you need
- you might want to skip bad records without aborting the whole job
- you might have incomplete logic while scaffolding a pipeline

**Analogy**:

- `break`: “Leave the store, you found the item.”
- `continue`: “Ignore this shelf, walk to the next one.”
- `pass`: “Stand still; do nothing (but keep the code structure valid).”

---

### 2. Formal Definition

- `break` exits the **innermost** loop immediately.
- `continue` skips the rest of the current iteration and proceeds to the next iteration.
- `pass` does nothing; it’s a syntactic placeholder.

---

### 3. Mental Model

Inside a loop body, Python’s execution pointer moves line-by-line.

- `continue` jumps execution to the “next iteration” step.
- `break` jumps execution to “after the loop”.
- `pass` is a no-op: it changes no state.

---

### 4. Step-by-Step Execution Trace

```python
nums = [1, 2, 3, 4]
seen = []
for n in nums:
    if n % 2 == 0:
        continue
    seen.append(n)
```

Iteration 1: `n=1` → no continue → `seen=[1]`  
Iteration 2: `n=2` → continue → `seen=[1]`  
Iteration 3: `n=3` → append → `seen=[1,3]`  
Iteration 4: `n=4` → continue → `seen=[1,3]`

---

### 5. Code Example + explain every line

Skip invalid records (data cleaning):

```python
for record in records:
    if not record.get("name"):
        continue
    if not record.get("email"):
        continue
    process_valid_record(record)
```

Line-by-line:

- Iterate each `record`.
- `record.get(...)` fetches a field or returns `None`.
- `if not ...:` treats missing/empty fields as falsey.
- `continue` skips bad records; the processing line runs only for valid ones.

---

### 6. Common Mistakes

#### Mistake: using `break` when you mean “skip”

- **Why the mistake happens**: “stop processing this item” feels like “stop”.
- **What Python is actually doing**: `break` stops the entire loop.

#### Mistake: expecting `pass` to “skip”

- **Why the mistake happens**: `pass` sounds like “pass over”.
- **What Python is actually doing**: it does nothing and then continues to the next statement.

---

### 7. Interview Perspective

#### Beginner Interview Question

What is the difference between `break` and `continue`?

#### Intermediate Interview Question

In nested loops, which loop does `break` exit?

#### Expected Answer

- `continue` skips to the next iteration; `break` exits the loop.
- `break` exits the **innermost** loop only.

---

### 8. Data Engineering Connections

- **`continue`**: drop/skip bad rows while keeping the pipeline moving.
- **`break`**: early stop for sampling or first-match searches.
- **`pass`**: temporary scaffolding (replace quickly).

---

### 9. Knowledge Check

1. When you see `continue`, what part of the loop body will not run?
2. Why can `break` in nested loops be surprising?
3. Why is `pass` not a flow-control tool?

---

## 9.4 The Loop `else`: A Search Result, Not a “Fallback”

### 1. Intuition First

When you search, you want:

- behavior if found
- behavior if not found after searching everything

Loop `else` expresses “not found” without extra flags.

**Analogy**: “Search every room. If you never stop early to say ‘found’, then do the ‘not found’ action.”

---

### 2. Formal Definition

The `else` clause on a `for` or `while` loop executes only if the loop terminates **normally** and **no `break` was executed**.

---

### 3. Mental Model

Two exit paths:

- normal completion → run `else`
- exit via `break` → skip `else`

---

### 4. Step-by-Step Execution Trace

We’ll trace two runs of the *same* loop: one where we find the thing (so we `break`), and one where we don’t (so the `else` runs).

#### Trace A: Match found → `break` happens → `else` is skipped

```python
lines = ["ok", "still ok", "ERROR: disk full", "more lines..."]
needle = "ERROR"

for line in lines:
    if needle in line:
        found = line
        break
else:
    found = None
```

Iteration 1:

- `line = "ok"`
- `"ERROR" in "ok"` → `False`
- no `break`

Iteration 2:

- `line = "still ok"`
- `"ERROR" in "still ok"` → `False`
- no `break`

Iteration 3:

- `line = "ERROR: disk full"`
- `"ERROR" in "ERROR: disk full"` → `True`
- `found = "ERROR: disk full"`
- `break` executes → loop exits immediately

State of variables after loop:

- `found` is the matching line
- the `else` block did not run

#### Trace B: No match → no `break` → `else` runs

Same loop, different data:

- `lines = ["ok", "still ok", "all good"]`

Iteration 1: `"ERROR" in "ok"` → `False`  
Iteration 2: `"ERROR" in "still ok"` → `False`  
Iteration 3: `"ERROR" in "all good"` → `False`  
Loop ends normally (iterator exhausted) → `else` runs → `found = None`

---

### 5. Code Example + explain every line

```python
needle = "ERROR"

for line in lines:
    if needle in line:
        print("Found:", line)
        break
else:
    print("No error lines found")
```

Line-by-line:

- Loop scans each `line`.
- If match found, print and `break` (early exit).
- If no break happens, the loop ends normally and `else` runs.

---

### 6. Common Mistakes

- **Assuming `else` means “condition became false”**: that’s `if/else`, not loop `else`.
- **Forgetting exceptions skip `else`**: exceptions jump out of the loop entirely.

---

### 7. Interview Perspective

#### Beginner Interview Question

When does a loop `else` run?

#### Intermediate Interview Question

Why is `for-else` good for search problems?

#### Expected Answer

- It runs only when the loop completes without `break`.
- It expresses “not found” cleanly without extra flags.

---

### 8. Data Engineering Connections

- Search logs for patterns with a clear “not found” outcome.
- Validate that at least one record meets a condition; if none, fail the pipeline early.

---

### 9. Knowledge Check

1. What event prevents the loop `else` from running?
2. Why does `for-else` reduce the need for “found = False” flags?
3. Why doesn’t loop `else` behave like `if/else`?

---

## 9.5 `enumerate()`: Indexing Without the Bugs

### 1. Intuition First

You often want the item *and* its position:

- show line numbers in error messages
- log progress (“row 5000”)

**Analogy**: a numbered roster that hands you “(position, person)” together.

---

### 2. Formal Definition

`enumerate(iterable, start=0)` returns an iterator that yields `(index, item)` pairs where the index starts at `start`.

---

### 3. Mental Model

`enumerate` wraps an iterator and keeps an internal counter:

- pull next item
- output `(counter, item)`
- increment counter

---

### 4. Step-by-Step Execution Trace

With `start=1`, the first yielded index is 1, then 2, and so on—regardless of whether the source has a `len()`.

---

### 5. Code Example + explain every line

```python
with open("data.txt") as f:
    for line_num, raw in enumerate(f, start=1):
        line = raw.rstrip("\n")
        process_line(line, line_num)
```

Line-by-line:

- File iteration streams lines.
- `enumerate(..., start=1)` provides human-friendly line numbers.
- `rstrip("\n")` removes only the newline, not meaningful spaces.

---

### 6. Common Mistakes

- **Using `range(len(x))` by habit**: fails on iterators and is less clear.
- **Off-by-one numbering**: choose `start=1` for file line numbers.

---

### 7. Interview Perspective

#### Beginner Interview Question

What does `enumerate` return?

#### Intermediate Interview Question

Why is `enumerate(file)` useful?

#### Expected Answer

It yields `(index, item)` pairs lazily, which is ideal for streaming sources and better error reporting.

---

### 8. Data Engineering Connections

Progress logging and line-numbered error reporting are foundational in production API workers and import jobs.

---

### 9. Knowledge Check

1. Why doesn’t `enumerate` need `len()`?
2. Why is `enumerate` especially good on files and generators?
3. When would you use `start=1`?

---

## 9.6 `zip()`: Parallel Iteration (and Length Mismatches)

### 1. Intuition First

You often have aligned sequences (like columns). `zip` lets you walk them together safely.

**Analogy**: a zipper combines two sides one pair at a time.

---

### 2. Formal Definition

`zip(*iterables)` returns an iterator of tuples, taking one item from each iterable per step. By default it stops at the shortest iterable.

---

### 3. Mental Model

`zip` creates iterators for each input, then on each step pulls one value from each and forms a tuple.
If any iterator ends, `zip` ends.

---

### 4. Step-by-Step Execution Trace

This trace shows the most important behavior: **default `zip` stops at the shortest input**.

```python
names = ["Alice", "Bob", "Charlie"]
ages = [30, 25]

for pair in zip(names, ages):
    print(pair)
```

Iteration 1:

- internal state: `zip` has two underlying iterators (one over `names`, one over `ages`)
- pulls next from `names` → `"Alice"`
- pulls next from `ages` → `30`
- produces `("Alice", 30)`

Iteration 2:

- pulls next from `names` → `"Bob"`
- pulls next from `ages` → `25`
- produces `("Bob", 25)`

Iteration 3:

- pulls next from `names` → `"Charlie"`
- pulls next from `ages` → `StopIteration` (ages is exhausted)
- `zip` stops immediately (so `("Charlie", ?)` is never produced)

State of variables:

- the loop ran exactly 2 times
- `"Charlie"` existed in `names` but had no partner in `ages`, so it was dropped

---

### 5. Code Example + explain every line

```python
names = ["Alice", "Bob"]
ages = [30, 25, 35]

# Safer when you expect equal lengths:
for name, age in zip(names, ages, strict=True):
    print(name, age)
```

Line-by-line:

- `zip(..., strict=True)` forces length equality; mismatch raises `ValueError`.
- This prevents silent data loss.

If unequal lengths are expected:

```python
from itertools import zip_longest

for name, age in zip_longest(names, ages, fillvalue=None):
    print(name, age)
```

Line-by-line:

- continues until the longest ends
- fills missing values with `None`

---

### 6. Common Mistakes

- **Silent truncation**: default `zip` may drop data.
- **Assuming `zip` builds a list**: `zip` is lazy; it yields on demand.

---

### 7. Interview Perspective

#### Beginner Interview Question

What does `zip(a, b)` produce?

#### Intermediate Interview Question

What happens when lengths differ, and how do you protect against that?

#### Expected Answer

It yields tuples of aligned items. Default stops at shortest; use `strict=True` or `zip_longest` depending on intent.

---

### 8. Data Engineering Connections

Length mismatches often mean data corruption. Fail-fast (`strict=True`) is a strong default in pipelines when alignment is required.

---

### 9. Knowledge Check

1. Why does default `zip` stop at the shortest input?
2. When is truncation a bug vs a feature?
3. What does `strict=True` protect you from?

---

## 9.7 `range()`: A Lazy Numeric Sequence (Not a Big List)

### 1. Intuition First

Sometimes you truly want “counting” or controlled stepping without storing all numbers.

**Analogy**: `range` is a recipe for numbers, not a box of numbers.

---

### 2. Formal Definition

`range(start, stop, step)` represents an immutable arithmetic progression of integers and produces them lazily.

---

### 3. Mental Model

`range` stores only `start`, `stop`, `step`.

Internally, Python can compute:

- **the next value** by adding `step`
- **the i-th value** by \(start + i \times step\)
- **membership** (`x in range(...)`) by checking if \(x\) fits the arithmetic progression and is within bounds

That’s why memory stays \(O(1)\): it’s a compact “math description”, not a container of all values.

---

### 4. Step-by-Step Execution Trace

We’ll trace `range(2, 8, 2)`.

What the object means:

- start at 2
- add 2 each time
- stop *before* 8 (stop is exclusive)

Iteration 1:

- current value = 2

Iteration 2:

- current value = 4

Iteration 3:

- current value = 6

Next would be 8, but `stop` is exclusive, so iteration ends.

---

### 5. Code Example + explain every line

```python
for _ in range(3):
    run_step()
```

- `range(3)` represents three iterations (0,1,2).
- `_` means “I don’t need this loop variable”.
- `run_step()` runs three times.

---

### 6. Common Mistakes

- **Off-by-one**: stop is exclusive.
- **Materializing huge ranges**: `list(range(...))` can explode memory.

---

### 7. Interview Perspective

**Beginner**: Does `range(10**9)` allocate a billion ints?  
**Intermediate**: Why can membership be fast for `x in range(...)`?  
**Expected Answer**: range is lazy and arithmetic-based.

---

### 8. Data Engineering Connections

`range` helps in controlled loops (retries, fixed steps), but many data engineering tasks should iterate real data sources rather than indexes.

---

### 9. Knowledge Check

1. Why is `range` called lazy?
2. Why is stop exclusive?
3. When should you avoid converting a range to a list?

---

## 9.8 Data Engineering Patterns: Streaming, Batching, Progress

### 9.8.1 Streaming a File Line-by-Line

#### 1. Intuition First

Large files must be streamed, not fully loaded.

- **Why this concept exists**: data files can be gigabytes; memory is limited.
- **What problem it solves**: process data incrementally without `MemoryError`.
- **When you need it**: logs, CSV/JSONL, exports, backfills.
- **Analogy**: reading a long scroll: you unroll one part, read it, and move forward—without photocopying the whole scroll.

#### 2. Formal Definition

File objects are iterators over lines.

#### 3. Mental Model

The file maintains a cursor (current position in the file).

Each iteration:

- reads bytes until a newline (or EOF)
- decodes them into a Python string
- advances the cursor so the next iteration continues from where you left off

This is iterator behavior: “one item at a time”.

#### 4. Step-by-Step Execution Trace

Iteration 1:

- Python calls `next(f)` internally
- file reads line 1 (up to newline), cursor advances
- loop variable receives line 1

Iteration 2:

- `next(f)` reads line 2, cursor advances again

...

Final iteration:

- `next(f)` attempts to read but hits EOF
- file iterator raises `StopIteration`
- `for` catches it and exits

#### 5. Code Example + explain every line

```python
with open("data.txt") as f:
    for line_num, raw in enumerate(f, start=1):
        line = raw.rstrip("\n")
        process_line(line, line_num)
```

Line-by-line:

- `with open("data.txt") as f:` opens the file and guarantees it closes even if errors happen.
- `enumerate(f, start=1)` streams lines **and** counts them for human-friendly line numbers.
- `raw.rstrip("\n")` removes only the newline character at the end (so you don’t accidentally delete meaningful spaces).
- `process_line(...)` is your parsing/validation/transformation step.

#### 6. Common Mistakes

- using `read()` on huge files
- using `strip()` when whitespace is meaningful

#### 7. Interview Perspective

**Beginner**: why is file iteration memory efficient?  
**Intermediate**: why prefer `rstrip("\n")` to `strip()` here?  
**Expected Answer**: streaming; avoid removing meaningful spaces.

#### 8. Data Engineering Connections

Log processing, CSV/JSONL ingestion, pre-validation steps.

#### 9. Knowledge Check

1. What state does the file object maintain during iteration?
2. Why can `strip()` be dangerous in cleaning?
3. Why does `with open(...)` matter in production?

---

### 9.8.2 Batch Processing Without Loading Everything

#### 1. Intuition First

Batching improves throughput without sacrificing streaming.

- **Why this concept exists**: per-row writes to databases/APIs are often slow (network + transaction overhead).
- **What problem it solves**: turn “many tiny writes” into “fewer large writes”.
- **When you need it**: inserts, uploads, bulk transforms, warehouse loads.
- **Analogy**: carrying groceries: you fill a bag (batch) and make fewer trips.

#### 2. Formal Definition

Group records into fixed-size chunks and flush them downstream.

#### 3. Mental Model

Append into `batch`, flush when full, flush final partial batch at end.

#### 4. Step-by-Step Execution Trace

Batch size \(= 3\), records \(= [A, B, C, D, E]\)

- Start: `batch = []`
- Read A → `batch = [A]`
- Read B → `batch = [A, B]`
- Read C → `batch = [A, B, C]` (full) → flush → reset `batch = []`
- Read D → `batch = [D]`
- Read E → `batch = [D, E]`
- End of input → flush leftover `[D, E]`

#### 5. Code Example + explain every line

```python
def process_in_batches(records, batch_size=1000):
    batch = []
    for record in records:
        batch.append(record)
        if len(batch) >= batch_size:
            insert_batch(batch)
            batch = []
    if batch:
        insert_batch(batch)
```

Line-by-line:

- `batch = []` starts empty.
- Each `record` is appended until the batch reaches the size threshold.
- `insert_batch(batch)` is the expensive operation you want to do less often.
- `batch = []` creates a *new* list, so you don’t accidentally mutate the list you just passed to `insert_batch`.
- `if batch:` flushes the final partial batch (critical for correctness).

#### 6. Common Mistakes

- forgetting the final flush
- mutating a shared batch list after handing it off

#### 7. Interview Perspective

**Beginner**: why batch inserts?  
**Intermediate**: what happens if you forget final flush?  
**Expected Answer**: throughput; data loss.

#### 8. Data Engineering Connections

Warehouse loads, bulk APIs, efficient persistence.

#### 9. Knowledge Check

1. Why is the final partial batch unavoidable?
2. Why can `batch = []` be safer than `batch.clear()` in some designs?
3. Why is batching compatible with streaming iterators?

---

### 9.8.3 Progress Tracking Without Slowing Everything Down

#### 1. Intuition First

Long jobs need visibility, but per-row logging is too expensive.

- **Why this concept exists**: you need observability without killing throughput.
- **What problem it solves**: provide “heartbeat” signals in long-running jobs.
- **When you need it**: backfills, big ingestions, batch transforms.
- **Analogy**: a road trip: you don’t announce every meter; you announce every 10 miles.

#### 2. Formal Definition

Use a counter and emit logs every N items.

#### 3. Mental Model

Counter increments each record; modulo check controls logging frequency.

Internally, you’re trading:

- **more logs** → more I/O overhead → slower job
- **fewer logs** → less overhead → less visibility

The modulo rule (“every N records”) gives a predictable upper bound on logging.

#### 4. Step-by-Step Execution Trace

Only multiples of N produce logs; others do work silently.

#### 5. Code Example + explain every line

```python
for i, record in enumerate(records, start=1):
    process(record)
    if i % 10_000 == 0:
        print("processed", i, "records")
```

#### 6. Common Mistakes

- logging every iteration (I/O bottleneck)
- assuming `len(records)` exists for streaming sources

#### 7. Interview Perspective

**Beginner**: why not print every iteration?  
**Intermediate**: why can `len(generator)` fail?  
**Expected Answer**: I/O is slow; generators have no length.

#### 8. Data Engineering Connections

Backfills, batch jobs, monitoring and incident response.

#### 9. Knowledge Check

1. Why is printing often a bottleneck in Python loops?
2. Why can iterators not know their total length?
3. How can you log progress without knowing total length?

---

## 9.9 Worked Example: Total Completed Revenue (NexusMart)

### 1. Intuition First

Compute revenue by summing line amounts, but only for completed orders.

### 2. Formal Definition

\[
\text{total} = \sum_{\text{status=completed}} (\text{qty} \times \text{unit\_price})
\]

### 3. Mental Model

Use `total` as an accumulator; skip non-completed orders; add each completed line amount.

### 4. Step-by-Step Execution Trace

Assume `ORDERS` contains these simplified rows:

1. completed, qty=1, unit_price=1299.99
2. completed, qty=2, unit_price=29.99
3. completed, qty=1, unit_price=449.99
4. pending, qty=1, unit_price=9.99
5. cancelled, qty=1, unit_price=19.99

Start:

- `total = 0.0`

Iteration 1:

- status is completed → keep going
- line amount = \(1 \times 1299.99 = 1299.99\)
- `total` becomes 1299.99

Iteration 2:

- completed
- line amount = \(2 \times 29.99 = 59.98\)
- `total` becomes 1359.97

Iteration 3:

- completed
- line amount = \(1 \times 449.99 = 449.99\)
- `total` becomes 1809.96

Iteration 4:

- pending → `continue`
- `total` unchanged (still 1809.96)

Iteration 5:

- cancelled → `continue`
- `total` unchanged (still 1809.96)

State of variables at end:

- `total = 1809.96`
- `order` is still defined and refers to the last iterated order (Python loop variable behavior)

### 5. Code Example + explain every line

```python
from nexusmart import ORDERS

total = 0.0
for order in ORDERS:
    if order["status"] != "completed":
        continue
    total += order["qty"] * order["unit_price"]

print(f"${total:,.2f}")
```

Line-by-line:

- `from nexusmart import ORDERS`: imports the dataset (a sequence of order dicts).
- `total = 0.0`: initializes the accumulator; this is part of correctness.
- `for order in ORDERS:` iterates one order record at a time.
- `order["status"] != "completed"`: checks business logic.
- `continue`: skip non-completed orders so the “happy path” stays unindented.
- `order["qty"] * order["unit_price"]`: compute revenue contribution for this order line.
- `total += ...`: add it to the running total.
- `print(f"${total:,.2f}")`: format as currency-style output.

### 6. Common Mistakes

- forgetting to initialize `total`
- using truthiness checks like `if order["status"]:` (wrong for statuses)

### 7. Interview Perspective

**Beginner**: why use `continue` here?  
**Intermediate**: how to handle missing keys robustly?  
**Expected Answer**: keep happy path clean; validate schema or use `get()` with checks.

### 8. Data Engineering Connections

Filtering + derived fields + aggregation is the core of many reporting endpoints and analytics jobs.

### 9. Knowledge Check

1. Why is accumulator initialization part of correctness?
2. Why is truthiness dangerous for status checks?
3. What’s the difference between skipping a record and stopping the pipeline?

---

## 9.10 Critical Pitfall: Modifying a List While Iterating

### 1. Intuition First

Removing from a list while iterating shifts positions and can cause skipped elements.

### 2. Formal Definition

Mutating a list during iteration can lead to skipped elements because iteration order depends on indices that change as you remove items.

### 3. Mental Model

The iterator advances an internal index; removals shift elements left; index advancement can jump over items.

### 4. Step-by-Step Execution Trace

We’ll trace an actual buggy run:

```python
items = [1, 2, 3, 4]
for x in items:
    if x % 2 == 0:
        items.remove(x)
```

Start:

- `items = [1, 2, 3, 4]`

Iteration 1:

- `x = 1` → odd → don’t remove
- list stays `[1, 2, 3, 4]`

Iteration 2:

- `x = 2` → even → remove 2
- list becomes `[1, 3, 4]` (3 shifts into the index position where 2 used to be)

Iteration 3 (surprising part):

- the iterator advances to the next index
- but because the list shifted, the next element seen is now `4`
- `x = 4` → remove 4 → list becomes `[1, 3]`

Loop ends:

- `3` was never checked, so it could have been wrongly kept or wrongly skipped depending on your condition

### 5. Code Example + explain every line

Safe filtering:

```python
items = [1, 2, 3, 4]
items = [x for x in items if x % 2 != 0]
```

### 6. Common Mistakes

- relying on “it worked once”
- mixing mutation and traversal in the same loop

### 7. Interview Perspective

**Beginner**: why is this risky?  
**Intermediate**: give two safe fixes.  
**Expected Answer**: shifting indices; build new list or iterate copy.

### 8. Data Engineering Connections

In-place removals can silently leave dirty data in cleaning pipelines.

### 9. Knowledge Check

1. What changes in a list when you remove an element?
2. Why does that interact badly with iteration?
3. Why is “filter then assign” usually safer?

---

## What’s Next

**Part 10: Functions** — reusable pipeline steps, scope, closures, decorators.

---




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




# Part 11: Comprehensions

> **After Part 10** you write functions and loops. Here you express **transforms and filters** in one line — the idiomatic Python style Pandas vectorization will mirror later.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| `for` loops; `if` / filtering | 8–9 |
| Lists, sets, dicts | 7 |
| Functions returning values | 10 |

**Not in this chapter:** custom generator functions with `yield` (**12**).

---

## Learning Objectives

1. Write **list, set, and dict** comprehensions with optional `if` filters  
2. Choose **list vs generator** expression for memory  
3. Build **lookup dicts** and rename maps for ETL  
4. Know when a comprehension is **too complex** for one line  
5. Compute NexusMart metrics with comprehensions and gen expressions  

---

## 11.1 List Comprehensions

### Formal Definition

A **list comprehension** is a concise way to create lists by applying an expression to each element of an iterable, optionally filtering elements. It's syntactic sugar over a `for` loop with `append()`.

### Syntax

```python
# Basic: [expression for item in iterable]
squares = [x**2 for x in range(10)]

# With filter: [expression for item in iterable if condition]
even_squares = [x**2 for x in range(10) if x % 2 == 0]

# With transformation + filter
clean_names = [name.strip().title() for name in raw_names if name.strip()]

# Nested loops
pairs = [(x, y) for x in range(3) for y in range(3)]
# Equivalent to:
# for x in range(3):
#     for y in range(3):
#         pairs.append((x, y))
```

### Comparison: Comprehension vs Loop

```python
# Traditional loop
result = []
for record in records:
    if record['status'] == 'active':
        result.append(record['name'].upper())

# List comprehension — same logic, more readable
result = [r['name'].upper() for r in records if r['status'] == 'active']
```

### Performance

```python
import timeit

# List comprehension is ~30% faster than equivalent loop
# Because it's optimized at the bytecode level

# Loop
def with_loop():
    result = []
    for i in range(10000):
        result.append(i ** 2)
    return result

# Comprehension
def with_comp():
    return [i ** 2 for i in range(10000)]

# Comprehension wins — fewer bytecode instructions, no attribute lookup for append
```

### When NOT to Use Comprehensions

```python
# ❌ Too complex — use a loop instead
result = [
    transform(x, y, z) 
    for x in data 
    if validate(x) 
    for y in x.children 
    if y.active 
    for z in y.items 
    if z.value > threshold
]

# ✅ Better as a loop with clear steps
result = []
for x in data:
    if not validate(x):
        continue
    for y in x.children:
        if not y.active:
            continue
        for z in y.items:
            if z.value > threshold:
                result.append(transform(x, y, z))
```

**Rule of thumb**: If a comprehension doesn't fit on one or two readable lines, use a loop.

---

## 11.2 Set Comprehensions

```python
# Create a set of unique values
unique_cities = {record['city'] for record in records}

# With filtering
large_cities = {r['city'] for r in records if r['population'] > 1_000_000}

# Deduplication with transformation
normalized_emails = {email.strip().lower() for email in raw_emails}
```

---

## 11.3 Dictionary Comprehensions

```python
# Basic dict comprehension
squares = {x: x**2 for x in range(6)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Swap keys and values
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
# {1: 'a', 2: 'b', 3: 'c'}

# Build lookup table
users_by_id = {u['id']: u for u in users_list}

# Filter a dictionary
config = {"host": "db", "port": 5432, "debug": True, "verbose": True}
non_bool_config = {k: v for k, v in config.items() if not isinstance(v, bool)}
```

### Data Engineering: Schema Mapping

```python
# Column rename mapping
column_map = {"old_name": "new_name", "cust_id": "customer_id", "amt": "amount"}

def rename_columns(record, mapping):
    return {mapping.get(k, k): v for k, v in record.items()}

# Type coercion mapping
type_map = {"id": int, "name": str, "amount": float, "active": bool}

def coerce_types(record, type_map):
    return {k: type_map[k](v) if k in type_map else v for k, v in record.items()}
```

---

## 11.4 Generator Expressions

### Formal Definition

A **generator expression** looks like a list comprehension but uses parentheses `()` instead of brackets `[]`. It creates a **lazy iterator** that generates values one at a time, using O(1) memory.

### ⚠️ Critical Difference: List Comprehension vs Generator Expression

> **❌ Wrong Mental Model**: "Generator expressions are just a different syntax for list comprehensions."
>
> **✅ Correct Mental Model**: "List comprehensions create the **entire list in memory**. Generator expressions create a **lazy iterator** that produces values one at a time. For large datasets, this difference is the difference between running and crashing."

```python
import sys

# List comprehension — creates ALL values in memory
lst = [x**2 for x in range(1_000_000)]
print(sys.getsizeof(lst))        # ~8,000,056 bytes (8 MB)

# Generator expression — creates values on demand
gen = (x**2 for x in range(1_000_000))
print(sys.getsizeof(gen))        # 200 bytes (constant!)

# Both can be iterated the same way
total_list = sum([x**2 for x in range(1_000_000)])   # Creates list first
total_gen = sum(x**2 for x in range(1_000_000))      # Never creates list
# Same result, but gen version uses O(1) memory
```

### When to Use Generator Expressions

| Use Generator Expression | Use List Comprehension |
|---|---|
| Processing large datasets | Need to access elements multiple times |
| Only need to iterate once | Need random access (`result[i]`) |
| As argument to `sum()`, `max()`, `min()`, `any()`, `all()` | Need `len()`, slicing, or indexing |
| Memory is a concern | Result list is small |

```python
# Perfect for aggregation (single pass)
total = sum(sale['amount'] for sale in sales if sale['status'] == 'completed')
avg = sum(r['score'] for r in records) / len(records)
has_error = any(r['status'] == 'error' for r in records)
all_valid = all(r.get('email') for r in records)

# Finding first match
first_error = next((r for r in records if r['status'] == 'error'), None)
```

### Data Engineering: Memory-Efficient Processing

```python
# Process millions of records without loading all into memory
def read_records(filepath):
    """Generator that yields one record at a time."""
    with open(filepath) as f:
        for line in f:
            yield json.loads(line)

# Chain generators for lazy pipeline
records = read_records('data.jsonl')
active = (r for r in records if r['active'])
transformed = (transform(r) for r in active)
# NOTHING has been processed yet — all lazy!

# Processing happens here, one record at a time
for record in transformed:
    insert_to_db(record)
```

---

## Worked Example: NexusMart Completed Line Totals

```python
from nexusmart import ORDERS

# List comprehension — materialize all totals
totals = [
    o["qty"] * o["unit_price"]
    for o in ORDERS
    if o["status"] == "completed"
]
revenue = sum(totals)

# Generator expression — same logic, no intermediate list
revenue = sum(
    o["qty"] * o["unit_price"]
    for o in ORDERS
    if o["status"] == "completed"
)

# Dict comprehension — lookup by order_id
orders_by_id = {o["order_id"]: o for o in ORDERS}

# Set comprehension — unique statuses
statuses = {o["status"] for o in ORDERS}
```

### Execution Trace (`revenue` generator form)

```
Iterator over ORDERS:
  order 1 completed → yield 1299.99 → running sum
  order 2 completed → yield 59.98
  order 3 completed → yield 449.99
  order 4 pending   → skipped by if
  order 5 cancelled → skipped
sum() consumes generator → 1809.96
```

---

## Summary

| Type | Syntax | Creates | Memory |
|---|---|---|---|
| List Comprehension | `[expr for x in iter]` | `list` | O(n) — all in memory |
| Set Comprehension | `{expr for x in iter}` | `set` | O(n) — all in memory |
| Dict Comprehension | `{k: v for x in iter}` | `dict` | O(n) — all in memory |
| Generator Expression | `(expr for x in iter)` | lazy iterator | O(1) — one at a time |

---

## Practice Problems

1. List comp: emails of US customers from `CUSTOMERS`.  
2. Dict comp: `product_id → name` from `PRODUCTS`.  
3. Set comp: unique `category` values in `PRODUCTS`.  
4. Generator: count orders where `unit_price > 100` without building a list.  
5. Refactor a 3-nested comprehension into nested loops (readability exercise).  

---

## Interview Questions

**Beginner:** List comp vs `for` + `append`? — Same semantics; comp often faster and more readable.  

**Intermediate:** When use `(x for x in iter)` vs `[x for x in iter]`? — Generator for single-pass / large data; list for reuse and indexing.  

**Advanced:** Can dict comp keys collide? — Yes; later keys overwrite earlier.  

---

## Professional Notes

- Prefer **gen expressions** inside `sum()`, `any()`, `max()` for large files.  
- **Dict comprehensions** are the standard pattern for id → record lookups.  
- If a comprehension needs **comments**, use a loop instead.  

---

## What's Next

**Part 12: Iterables, Iterators, and Generators** — the protocol behind comprehensions and streaming ETL.

---

## Revision Checklist

- [ ] Can you write list, set, dict comprehensions with filtering?
- [ ] Can you explain when to use a generator expression vs list comprehension?
- [ ] Can you explain the memory difference between `[x for x in range(10**7)]` and `(x for x in range(10**7))`?
- [ ] Can you use generator expressions with `sum()`, `any()`, `all()`?
- [ ] Can you refactor a complex comprehension into a readable loop?
- [ ] Can you build data engineering lookup tables with dict comprehensions?
- [ ] Can you chain generator expressions for lazy data pipelines?

---




# Part 12: Iterables, Iterators, and Generators

> **This is one of the most important chapters in the handbook.** After Parts 9 and 11, you used `for` and comprehensions without seeing the machinery. Here you learn the **iteration protocol** — the foundation of streaming HTTP responses, log tailing, bulk imports, and memory-efficient background jobs.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| `for` loop desugaring (conceptual) | 9 |
| Generator expressions | 11 |
| Functions; `yield` keyword mentioned | 10 |

**Not in this chapter:** `async for` / async generators.

---

## Learning Objectives

1. Distinguish **iterable** vs **iterator** vs **generator**  
2. Use `iter()` / `next()` manually and explain `StopIteration`  
3. Write **generator functions** and chain lazy service stages  
4. Explain **iterator exhaustion** and why generators are one-shot  
5. Stream NexusMart orders from a generator without loading all rows into RAM  

---

## 12.1 The Iterable Protocol

### Formal Definition

An **iterable** is any object that can return an iterator. Technically, it's any object that implements the `__iter__()` method (which returns an iterator), OR the `__getitem__()` method with integer indices starting from 0.

![Iterator Protocol](diagrams/iterator_protocol.png)

### What Objects Are Iterable?

| Object | Iterable? | How |
|---|---|---|
| `list`, `tuple` | ✅ | Has `__iter__()` |
| `str` | ✅ | Has `__iter__()` |
| `dict` | ✅ | Iterates over keys |
| `set`, `frozenset` | ✅ | Has `__iter__()` |
| `range` | ✅ | Has `__iter__()` |
| `file` | ✅ | Has `__iter__()` (yields lines) |
| `int`, `float` | ❌ | Not iterable |
| `None` | ❌ | Not iterable |
| Generator objects | ✅ | Is itself an iterator |

### Testing if Something is Iterable

```python
# Method 1: Try iterating (EAFP — Pythonic)
try:
    iter(obj)
    print("Iterable")
except TypeError:
    print("Not iterable")

# Method 2: Check for protocol (LBYL)
from collections.abc import Iterable
print(isinstance([1,2,3], Iterable))   # True
print(isinstance(42, Iterable))         # False
```

---

## 12.2 The Iterator Protocol

### Formal Definition

An **iterator** is an object that implements two methods:
1. `__iter__()` — returns the iterator itself (so iterators are also iterable)
2. `__next__()` — returns the next value, or raises `StopIteration` when exhausted

### ⚠️ The Most Misunderstood Distinction in Python

> **❌ Wrong Mental Model**: "Iterable and iterator are the same thing."
>
> **✅ Correct Mental Model**: "An iterable is something you CAN iterate over. An iterator is the object that DOES the iterating — it maintains state (current position) and produces values one at a time."
>
> **Why Beginners Get Confused**: You can use both in a `for` loop, so they seem identical. But they behave very differently: an iterable can be iterated over **multiple times** (creates fresh iterator each time), while an iterator can only be consumed **once**.

```python
# ITERABLE — can iterate multiple times
my_list = [1, 2, 3]

# First iteration
for x in my_list:
    print(x)          # 1, 2, 3

# Second iteration — works fine!
for x in my_list:
    print(x)          # 1, 2, 3

# ITERATOR — can iterate only ONCE
my_iter = iter([1, 2, 3])

# First iteration
for x in my_iter:
    print(x)          # 1, 2, 3

# Second iteration — NOTHING! Iterator is exhausted.
for x in my_iter:
    print(x)          # (no output)
```

### Manual Iterator Usage

```python
my_list = [10, 20, 30]

# Get an iterator from the iterable
it = iter(my_list)       # Calls my_list.__iter__()

# Get values one at a time
print(next(it))          # 10  — Calls it.__next__()
print(next(it))          # 20
print(next(it))          # 30
# print(next(it))        # StopIteration exception!

# Safe: provide default
print(next(it, "DONE"))  # "DONE" (no exception)
```

### Building a Custom Iterator

```python
class CountDown:
    """Iterator that counts down from n to 1."""
    
    def __init__(self, start):
        self.current = start
    
    def __iter__(self):
        return self              # Iterator returns itself
    
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value

# Usage
for num in CountDown(5):
    print(num)               # 5, 4, 3, 2, 1
```

### What `for` Really Does

```python
# This for loop:
for item in [10, 20, 30]:
    print(item)

# Is equivalent to:
_iter = iter([10, 20, 30])     # Step 1: Get iterator
while True:
    try:
        item = next(_iter)      # Step 2: Get next value
    except StopIteration:
        break                   # Step 3: Stop on exhaustion
    print(item)                 # Step 4: Execute body
```

---

## 12.3 `iter()` and `next()`

### Two-Argument `iter()` — The Sentinel Form

```python
# iter(callable, sentinel) — calls callable until sentinel is returned
import random

# Roll a die until we get a 6
rolls = list(iter(lambda: random.randint(1, 6), 6))
print(rolls)   # e.g., [3, 2, 5, 1, 4] — stops BEFORE the 6

# Read lines from a file until empty line
with open('data.txt') as f:
    for line in iter(f.readline, ''):
        process(line)
```

---

## 12.4 Generators — The `yield` Keyword

### Formal Definition

A **generator function** is a function that contains the `yield` keyword. When called, it returns a **generator object** (which is an iterator) instead of executing the function body immediately.

![Generator Lifecycle](diagrams/generator_lifecycle.png)

### How Generators Work

```python
def countdown(n):
    """Generator that yields n, n-1, ..., 1"""
    print("Generator started")
    while n > 0:
        print(f"About to yield {n}")
        yield n                     # Suspend here, produce value
        print(f"Resumed after yielding {n}")
        n -= 1
    print("Generator exhausted")

# Creating the generator does NOT execute the function body
gen = countdown(3)
print(type(gen))    # <class 'generator'>

# Each next() call executes until the next yield
print(next(gen))    # "Generator started" → "About to yield 3" → returns 3
print(next(gen))    # "Resumed after yielding 3" → "About to yield 2" → returns 2
print(next(gen))    # "Resumed after yielding 2" → "About to yield 1" → returns 1
# next(gen)         # "Resumed after yielding 1" → "Generator exhausted" → StopIteration
```

### ⚠️ Generator Mental Model

> **❌ Wrong Mental Model**: "A generator is a function that returns a list of values."
>
> **✅ Correct Mental Model**: "A generator is a **resumable function** that suspends at each `yield` point, saving its entire local state (variables, instruction pointer). It produces values one at a time, **lazily** — nothing is computed until `next()` is called."

### Generator vs Function

| Aspect | Regular Function | Generator Function |
|---|---|---|
| Keyword | `return` | `yield` |
| Execution | Runs to completion | Suspends at each yield |
| Return type | Single value | Generator object (iterator) |
| Memory | Holds all results | O(1) — one value at a time |
| Reusable | Yes (call again) | No (exhausted after one pass) |
| State | Lost after return | Preserved between yields |

### ⚠️ Iterator Exhaustion — Critical Understanding

> **❌ Wrong Mental Model**: "I can loop over a generator multiple times."
>
> **✅ Correct Mental Model**: "A generator can only be iterated ONCE. After exhaustion, it produces no more values. To iterate again, you must create a new generator."

```python
def squares(n):
    for i in range(n):
        yield i ** 2

# Create generator
gen = squares(5)

# First pass — works
print(list(gen))     # [0, 1, 4, 9, 16]

# Second pass — EMPTY! Generator is exhausted
print(list(gen))     # [] ← Nothing!

# Must create a new generator
gen = squares(5)     # Fresh generator
print(list(gen))     # [0, 1, 4, 9, 16]
```

---

## 12.5 Lazy Evaluation

### Formal Definition

**Lazy evaluation** means values are computed only when needed — "on demand." This is the opposite of **eager evaluation**, where all values are computed immediately.

### Lazy vs Eager Comparison

```python
import sys

# EAGER — computes and stores ALL values immediately
eager = [x ** 2 for x in range(1_000_000)]
print(sys.getsizeof(eager))    # ~8 MB

# LAZY — computes values ONE AT A TIME when requested
lazy = (x ** 2 for x in range(1_000_000))
print(sys.getsizeof(lazy))     # ~200 bytes

# Both give the same results when consumed
print(sum(eager))
print(sum(lazy))               # Same total, fraction of the memory
```

### Chaining Lazy Operations

```python
# Build a pipeline of lazy transformations — NOTHING executes yet
def read_lines(path):
    with open(path) as f:
        for line in f:
            yield line.strip()

def parse_json(lines):
    for line in lines:
        yield json.loads(line)

def filter_active(records):
    for record in records:
        if record.get('active'):
            yield record

def transform(records):
    for record in records:
        yield {
            'id': record['id'],
            'name': record['name'].upper(),
            'score': record['score'] * 100,
        }

# Build pipeline — NO DATA FLOWS YET
lines = read_lines('data.jsonl')
records = parse_json(lines)
active = filter_active(records)
transformed = transform(active)

# NOW data flows — one record at a time through the entire chain
for record in transformed:
    insert_to_db(record)
# Peak memory: ONE record + overhead, regardless of file size
```

---

## 12.6 Streaming Data Processing

### Processing Files Larger Than RAM

```python
def process_large_csv(filepath, batch_size=10000):
    """Process a multi-GB CSV file with constant memory."""
    import csv
    
    def read_csv_records(path):
        with open(path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for record in reader:
                yield record
    
    def clean_record(record):
        return {
            'id': int(record['id']),
            'name': record['name'].strip().title(),
            'amount': float(record['amount']),
        }
    
    def batch_records(records, size):
        batch = []
        for record in records:
            batch.append(record)
            if len(batch) >= size:
                yield batch
                batch = []
        if batch:
            yield batch
    
    # Pipeline: read → clean → batch → insert
    raw = read_csv_records(filepath)
    cleaned = (clean_record(r) for r in raw)
    batches = batch_records(cleaned, batch_size)
    
    total = 0
    for batch in batches:
        insert_batch_to_db(batch)
        total += len(batch)
        print(f"Inserted {total} records...")
    
    return total
```

### `yield from` — Delegating to Sub-Generators

```python
# Without yield from
def flatten(nested):
    for sublist in nested:
        for item in sublist:
            yield item

# With yield from (Python 3.3+) — cleaner
def flatten(nested):
    for sublist in nested:
        yield from sublist     # Delegates to sublist's iterator

list(flatten([[1, 2], [3, 4], [5]]))  # [1, 2, 3, 4, 5]

# Recursive flattening with yield from
def deep_flatten(data):
    for item in data:
        if isinstance(item, (list, tuple)):
            yield from deep_flatten(item)  # Recurse with yield from
        else:
            yield item

list(deep_flatten([1, [2, [3, 4], 5], [6, 7]]))  # [1, 2, 3, 4, 5, 6, 7]
```

### Generator `.send()` — Two-Way Communication

```python
def accumulator():
    """Generator that accumulates values sent to it."""
    total = 0
    while True:
        value = yield total    # Yield current total, receive new value
        if value is None:
            break
        total += value

gen = accumulator()
next(gen)            # Initialize (advance to first yield) → 0
gen.send(10)         # Send 10, get total → 10
gen.send(20)         # Send 20, get total → 30
gen.send(5)          # Send 5, get total → 35
```

---

## 12.7 Building an Iterable Class

```python
class DataStream:
    """Iterable that can be iterated multiple times (creates fresh iterator each time)."""
    
    def __init__(self, filepath):
        self.filepath = filepath
    
    def __iter__(self):
        """Return a fresh iterator each time."""
        with open(self.filepath) as f:
            for line in f:
                yield json.loads(line.strip())

# Can iterate multiple times!
stream = DataStream('data.jsonl')

# First pass — count records
count = sum(1 for _ in stream)

# Second pass — process records (creates NEW iterator via __iter__)
for record in stream:
    process(record)
```

---

## Common Mistakes

### Mistake 1: Trying to Iterate an Exhausted Generator

```python
gen = (x for x in range(5))
list_1 = list(gen)     # [0, 1, 2, 3, 4]
list_2 = list(gen)     # [] — EMPTY! Already exhausted

# Fix: Recreate the generator, or use a list if you need multiple passes
```

### Mistake 2: Confusing `return` and `yield`

```python
# This is a REGULAR function — returns a list
def get_items():
    return [1, 2, 3]

# This is a GENERATOR — yields items one at a time
def get_items():
    yield 1
    yield 2
    yield 3
```

### Mistake 3: Using a Generator Where a List is Needed

```python
gen = (x for x in range(10))
print(len(gen))     # TypeError: object of type 'generator' has no len()
print(gen[5])       # TypeError: 'generator' object is not subscriptable

# Generators don't support len(), indexing, or slicing
# Convert to list first if you need these operations
```

---

## Interview Questions

| Question | Key Answer |
|---|---|
| What is the difference between an iterable and an iterator? | Iterable has `__iter__()` that returns an iterator. Iterator has `__next__()` and maintains state. |
| Can you iterate over a generator twice? | No. Generators are exhausted after one pass. Create a new one. |
| What is lazy evaluation? | Values computed on demand, not in advance. O(1) memory for processing large datasets. |
| What does `yield` do? | Suspends the function, produces a value, saves state. Resumes on next `next()` call. |
| Why use generators over lists? | Memory efficiency. Process GB of data with constant memory. |
| What is `yield from`? | Delegates iteration to a sub-generator or iterable. |
| How does `for` loop work internally? | Calls `iter()` to get iterator, then `next()` repeatedly until `StopIteration`. |

---

## Summary

| Concept | Key Takeaway |
|---|---|
| **Iterable** | Has `__iter__()` → can be used in `for` loop; re-iterable |
| **Iterator** | Has `__next__()` → produces values one at a time; single-use |
| **Generator** | Function with `yield` → lazy iterator; O(1) memory |
| **Lazy evaluation** | Compute on demand → essential for large data processing |
| **yield from** | Delegate to sub-generator → cleaner recursive generators |
| **Exhaustion** | Generators/iterators are one-shot; lists are re-iterable |

## Worked Example: Lazy NexusMart Pipeline

```python
from nexusmart import ORDERS

def iter_completed(orders):
    for o in orders:
        if o["status"] == "completed":
            yield o

def line_totals(orders):
    for o in orders:
        yield o["order_id"], o["qty"] * o["unit_price"]

# Chain: no list of all orders in memory beyond ORDERS itself
for order_id, total in line_totals(iter_completed(ORDERS)):
    print(order_id, total)
```

Output: `(1, 1299.99)`, `(2, 59.98)`, `(3, 449.99)` — one line at a time.

---

## Practice Problems

1. Manually iterate a list with `it = iter([1,2,3])` and three `next()` calls.  
2. Write `read_lines(path)` generator yielding stripped lines.  
3. Explain why `list(gen); list(gen)` second call is empty.  
4. Implement a class `Countdown(n)` that is an iterator.  
5. Chain three generator stages: filter → transform → aggregate sum.  

---

## Data Engineering Connections

Generators are how data pipelines stay fast under load:

- **Streaming responses**: yield JSON lines or CSV chunks instead of building a 500MB list in memory.
- **Log processors**: tail files and webhook batches one event at a time.
- **Bulk imports**: read upload rows lazily in a Celery worker.
- **Pagination**: generator over DB cursor pages instead of `SELECT *` into RAM.

---

## Data Engineering Interview Perspective

**Beginner:** Iterable vs iterator?  
**Intermediate:** Why can't you iterate the same generator twice?  
**Advanced:** When would you expose a generator from an API endpoint vs materialize a list?  
**Answer trade-off:** generators save memory; lists allow random access and length — choose based on client needs and worker memory.

---

## Production Notes

- Materializing a million-row generator in a request handler causes OOM — stream or paginate.
- `yield from` simplifies delegating to sub-generators in nested JSON tree walks.
- Iterator exhaustion: calling `next()` twice on a consumed generator always raises `StopIteration`.

---

## Future Relevance

| Tool | Generators in practice |
|------|------------------------|
| **FastAPI** | `StreamingResponse` over a generator |
| **Django** | `StreamingHttpResponse` for large exports |
| **Celery** | Chunked processing in long tasks |
| **PostgreSQL** | Server-side cursors yield rows lazily |

---

## Professional Notes

- Prefer generators for large file reads and export endpoints.  
- `yield from` simplifies delegating to sub-generators in recursive tree walks.  
- Never materialize unbounded iterators in request handlers without pagination.  

---

## What's Next

**Part 13: Exception Handling** — fail safely in production APIs and workers.

---

## Revision Checklist

- [ ] Can you explain the difference between iterable and iterator?
- [ ] Can you manually use `iter()` and `next()` to iterate?
- [ ] Can you implement a custom iterator class with `__iter__` and `__next__`?
- [ ] Can you write a generator function and explain `yield` mechanics?
- [ ] Can you explain generator lifecycle: created → running → suspended → exhausted?
- [ ] Can you explain why generators are essential for large data processing?
- [ ] Can you chain generators into a lazy processing pipeline?
- [ ] Can you explain the iterator exhaustion problem and how to handle it?
- [ ] Can you use `yield from` for delegation?
- [ ] Can you design a class that is iterable but creates fresh iterators each time?

---




# Part 13: Exception Handling

> **After Part 12** you stream and transform data. Real data pipelines **fail** — networks drop, clients send bad JSON, databases time out. Here you handle failures without hiding bugs or returning wrong HTTP status codes.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Control flow; `try` syntax preview | 8 |
| Functions; `raise` | 10 |
| File I/O basics | 14 (can read after 13 if needed) |

---

## Learning Objectives

1. Distinguish **syntax errors** vs **runtime exceptions**  
2. Use `try` / `except` / `else` / `finally` correctly  
3. Define **custom exceptions** for service/API contracts  
4. Apply **EAFP** in data validation  
5. Log and re-raise for **Airflow-friendly** retries  

---

## 13.1 Errors vs Exceptions

### Formal Definition

- **Syntax Errors**: Detected during compilation (before execution). The code is structurally invalid.
- **Exceptions**: Detected during execution (runtime). The code is valid but encounters an error condition.

```python
# Syntax Error — caught at COMPILE time
# if True                    # SyntaxError: expected ':'

# Exception — caught at RUNTIME
x = 1 / 0                   # ZeroDivisionError
int("hello")                 # ValueError
my_dict["missing"]           # KeyError
```

### Exception Hierarchy (Key Classes)

```
BaseException
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
└── Exception                      ← Catch THIS (not BaseException)
    ├── StopIteration
    ├── ArithmeticError
    │   ├── ZeroDivisionError
    │   └── OverflowError
    ├── LookupError
    │   ├── KeyError
    │   └── IndexError
    ├── AttributeError
    ├── TypeError
    ├── ValueError
    ├── OSError
    │   ├── FileNotFoundError
    │   ├── PermissionError
    │   └── ConnectionError
    ├── RuntimeError
    │   └── RecursionError
    └── ImportError
        └── ModuleNotFoundError
```

---

## 13.2 `try` / `except` / `else` / `finally`

### Complete Syntax

```python
try:
    # Code that might raise an exception
    result = risky_operation()
except SpecificError as e:
    # Handle specific exception
    handle_error(e)
except (TypeError, ValueError) as e:
    # Handle multiple exception types
    handle_type_or_value_error(e)
except Exception as e:
    # Catch-all (but NOT KeyboardInterrupt, SystemExit)
    log_unexpected_error(e)
else:
    # Runs ONLY if no exception was raised
    process_result(result)
finally:
    # ALWAYS runs — exception or not, return or not
    cleanup_resources()
```

### Execution Flow

| Scenario | `try` | `except` | `else` | `finally` |
|---|---|---|---|---|
| No exception | ✅ Runs | ❌ Skipped | ✅ Runs | ✅ Runs |
| Exception caught | ✅ Partial | ✅ Runs | ❌ Skipped | ✅ Runs |
| Exception NOT caught | ✅ Partial | ❌ Skipped | ❌ Skipped | ✅ Runs (then propagates) |

### `else` Clause — When and Why

```python
# ✅ Using else to separate "try" from "process"
try:
    data = json.loads(raw_text)
except json.JSONDecodeError as e:
    log_error(f"Invalid JSON: {e}")
    data = {}
else:
    # Only runs if parsing succeeded — keep this OUT of try block
    # If process_data raises an exception, it won't be caught here
    process_data(data)
finally:
    cleanup()
```

**Why use `else`?** To avoid accidentally catching exceptions from code that should NOT be in the `try` block.

---

## 13.3 `raise` — Raising Exceptions

```python
# Raise with message
raise ValueError("Age must be positive")

# Raise without message
raise TypeError

# Re-raise the current exception (in except block)
try:
    process(data)
except ValueError:
    logging.error("Processing failed")
    raise                          # Re-raise the same exception

# Raise from another exception (chaining)
try:
    value = int(user_input)
except ValueError as original:
    raise RuntimeError("Invalid configuration") from original
```

---

## 13.4 Custom Exceptions

```python
# Basic custom exception
class PipelineError(Exception):
    """Base exception for data pipeline errors."""
    pass

class ExtractionError(PipelineError):
    """Raised when data extraction fails."""
    pass

class TransformationError(PipelineError):
    """Raised when data transformation fails."""
    pass

class ValidationError(PipelineError):
    """Raised when data validation fails."""
    def __init__(self, field, value, message):
        self.field = field
        self.value = value
        self.message = message
        super().__init__(f"Validation failed for {field}={value}: {message}")

# Usage
def validate_record(record):
    if not record.get('email'):
        raise ValidationError('email', record.get('email'), 'Email is required')
    if record.get('age', 0) < 0:
        raise ValidationError('age', record['age'], 'Age must be non-negative')

# Catching custom exceptions
try:
    validate_record(record)
except ValidationError as e:
    print(f"Field: {e.field}, Value: {e.value}, Error: {e.message}")
except PipelineError as e:
    print(f"Pipeline error: {e}")
```

---

## 13.5 Production Error Handling Patterns

### Pattern 1: Retry with Exponential Backoff

```python
import time
import random

def retry_with_backoff(func, max_retries=3, base_delay=1):
    """Retry a function with exponential backoff."""
    for attempt in range(max_retries):
        try:
            return func()
        except (ConnectionError, TimeoutError) as e:
            if attempt == max_retries - 1:
                raise  # Final attempt — let it propagate
            delay = base_delay * (2 ** attempt) + random.uniform(0, 1)
            print(f"Attempt {attempt + 1} failed: {e}. Retrying in {delay:.1f}s...")
            time.sleep(delay)
```

### Pattern 2: Collect Errors, Don't Fail Fast

```python
def process_batch(records):
    """Process records, collecting errors instead of stopping."""
    results = []
    errors = []
    
    for i, record in enumerate(records):
        try:
            result = transform_record(record)
            results.append(result)
        except Exception as e:
            errors.append({
                'index': i,
                'record': record,
                'error': str(e),
                'error_type': type(e).__name__,
            })
    
    error_rate = len(errors) / len(records) if records else 0
    if error_rate > 0.1:  # More than 10% errors — something is wrong
        raise RuntimeError(
            f"Error rate {error_rate:.1%} exceeds threshold. "
            f"Sample error: {errors[0]['error']}"
        )
    
    return results, errors
```

### Pattern 3: Context-Specific Exception Handling

```python
import json
import csv

def load_data(filepath):
    """Load data with format-specific error handling."""
    try:
        with open(filepath, encoding='utf-8') as f:
            if filepath.endswith('.json'):
                return json.load(f)
            elif filepath.endswith('.csv'):
                return list(csv.DictReader(f))
            else:
                raise ValueError(f"Unsupported format: {filepath}")
    except FileNotFoundError:
        raise FileNotFoundError(f"Data file not found: {filepath}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {filepath}: {e}")
    except UnicodeDecodeError:
        # Retry with different encoding
        with open(filepath, encoding='latin-1') as f:
            return list(csv.DictReader(f))
```

### Anti-Patterns to Avoid

```python
# ❌ NEVER: Bare except (catches EVERYTHING including KeyboardInterrupt)
try:
    process()
except:
    pass

# ❌ NEVER: Catch and silence
try:
    process()
except Exception:
    pass                    # Swallowing errors silently

# ❌ NEVER: Overly broad try block
try:
    data = load_data()
    cleaned = clean_data(data)
    result = transform(cleaned)
    save_result(result)     # Which line failed? Impossible to tell
except Exception as e:
    print(f"Something went wrong: {e}")

# ✅ BETTER: Narrow try blocks
data = load_data()          # Let this propagate if it fails
try:
    cleaned = clean_data(data)
except ValueError as e:
    log_error(f"Cleaning failed: {e}")
    cleaned = fallback_clean(data)
```

---

## Summary

| Concept | Key Takeaway |
|---|---|
| **try/except** | Catch specific exceptions, not bare `except:` |
| **else** | Runs only if no exception; keeps non-risky code out of `try` |
| **finally** | Always runs — use for cleanup (files, connections) |
| **raise** | Raise specific exceptions with clear messages |
| **Custom exceptions** | Create a hierarchy for your application/service layer |
| **Production** | Retry with backoff, collect errors, don't silence exceptions |

## Practice Problems

1. Wrap NexusMart `clean_csv_record` (Part 6) — catch `ValueError`, append to error list.  
2. Create `ServiceError` → `ValidationError`, `PersistenceError`.  
3. Implement retry decorator (3 attempts, exponential backoff).  
4. Explain why `except: pass` is unacceptable in production.  

---

## Interview Questions

**Beginner:** `try` / `except` / `finally` order of execution?  

**Intermediate:** When use `raise ... from e`? — Preserve cause chain.  

**Advanced:** Retry idempotency — same input twice must not double-load.  

---

## Data Engineering Connections

- Map exceptions to HTTP: `ValidationError` → 422, `NotFoundError` → 404, `AuthError` → 401.
- **Retry** only idempotent operations (GET, PUT with idempotency key) — not blind POST retries.
- **Error collection** in bulk imports: don't fail entire upload on one bad row unless policy requires it.
- **`finally`** closes DB connections and file handles — connection leaks crash workers.

---

## Data Engineering Interview Perspective

**Beginner:** `try` / `except` / `finally` order?  
**Intermediate:** When use `raise ... from e`?  
**Advanced:** How do you retry a payment API call safely?  
**Answer:** Exponential backoff; idempotency keys; distinguish transient (retry) vs permanent (4xx) failures.

---

## Production Notes

- `except: pass` in APIs hides incidents — always log and return structured error.
- Narrow `try` blocks so you know which layer failed (parse vs validate vs DB).
- Custom exception hierarchy enables global exception handlers in FastAPI/Django.

---

## Future Relevance

| Tool | Exception pattern |
|------|-------------------|
| **FastAPI** | `@app.exception_handler(ValidationError)` |
| **Django** | `middleware` + `Http404` / custom API exceptions |
| **Celery** | Task retries on transient failures only |
| **PostgreSQL** | `IntegrityError` → 409 Conflict mapping |

---

## What's Next

**Part 14: File Handling** — CSV, JSON, config files, and uploads on disk.

---

## Revision Checklist

- [ ] Can you explain the difference between syntax errors and exceptions?
- [ ] Can you use `try/except/else/finally` correctly?
- [ ] Can you create custom exception hierarchies?
- [ ] Can you implement retry logic with exponential backoff?
- [ ] Can you explain why bare `except:` is dangerous?
- [ ] Can you implement error collection for batch processing?
- [ ] Can you use exception chaining with `raise ... from ...`?
- [ ] Can you explain when to use `else` in try/except?

---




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




# Part 16: Object-Oriented Programming

> **After Part 15** you structure files. **Classes** model data engineering components — services, repositories, validators, domain models — with state and behavior. Python OOP is pragmatic, not Java.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Functions, `self` concept from methods preview | 10 |
| Dicts as records | 7 |
| Dunder methods preview | 5 |

---

## Learning Objectives

1. Define classes with `__init__`, instance vs class attributes  
2. Use **inheritance** and **composition** appropriately  
3. Implement key **dunder** methods (`__repr__`, `__eq__`)  
4. Use **`@dataclass`** for record types  
5. Model a `OrderService` / repository layer for NexusMart  

---

## 16.1 Classes and Objects

### Formal Definition

A **class** is a blueprint for creating objects. It defines attributes (data) and methods (behavior). An **object** (instance) is a concrete realization of a class.

```python
class DataRecord:
    """Represents a single domain record in a service layer."""
    
    # Class attribute (shared by all instances)
    record_count = 0
    
    def __init__(self, id, name, value):
        """Constructor — called when creating a new instance."""
        # Instance attributes (unique to each instance)
        self.id = id
        self.name = name
        self.value = value
        DataRecord.record_count += 1
    
    def to_dict(self):
        """Instance method — operates on a specific instance."""
        return {"id": self.id, "name": self.name, "value": self.value}
    
    def __repr__(self):
        """Official string representation."""
        return f"DataRecord(id={self.id}, name='{self.name}', value={self.value})"
    
    def __str__(self):
        """User-friendly string representation."""
        return f"{self.name}: {self.value}"

# Creating instances
r1 = DataRecord(1, "temperature", 23.5)
r2 = DataRecord(2, "humidity", 65.0)

print(r1)              # "temperature: 23.5" (calls __str__)
print(repr(r1))        # "DataRecord(id=1, name='temperature', value=23.5)"
print(r1.to_dict())    # {'id': 1, 'name': 'temperature', 'value': 23.5}
print(DataRecord.record_count)  # 2
```

### Class vs Instance Attributes

```python
class Config:
    default_timeout = 30           # Class attribute — shared by ALL instances
    
    def __init__(self, host):
        self.host = host           # Instance attribute — unique per instance
        self.timeout = Config.default_timeout  # Copy class attr to instance

c1 = Config("server1")
c2 = Config("server2")

c1.timeout = 60                    # Modifies ONLY c1's instance attribute
print(c1.timeout)                  # 60
print(c2.timeout)                  # 30 (unaffected)
print(Config.default_timeout)      # 30 (class attribute unchanged)
```

---

## 16.2 Methods

### Types of Methods

```python
class DataProcessor:
    processor_count = 0
    
    def __init__(self, name):
        self.name = name
        DataProcessor.processor_count += 1
    
    # INSTANCE METHOD — operates on an instance (self)
    def process(self, data):
        return [self.transform(item) for item in data]
    
    def transform(self, item):
        return item.strip().upper()
    
    # CLASS METHOD — operates on the class (cls), not instances
    @classmethod
    def get_count(cls):
        return cls.processor_count
    
    @classmethod
    def from_config(cls, config_dict):
        """Alternative constructor — creates instance from dict."""
        return cls(name=config_dict['name'])
    
    # STATIC METHOD — no access to instance or class
    @staticmethod
    def validate(data):
        """Utility function that doesn't need instance or class state."""
        return isinstance(data, list) and len(data) > 0

# Usage
dp = DataProcessor("cleaner")
dp.process(["  hello  ", "  world  "])    # Instance method

DataProcessor.get_count()                  # Class method — 1
dp2 = DataProcessor.from_config({"name": "enricher"})  # Alternative constructor

DataProcessor.validate([1, 2, 3])          # Static method — True
```

| Method Type | First Argument | Access | Use Case |
|---|---|---|---|
| Instance | `self` | Instance + class | Most methods — operate on specific instance |
| Class `@classmethod` | `cls` | Class only | Alternative constructors, class-level operations |
| Static `@staticmethod` | None | Neither | Utility functions logically grouped with the class |

---

## 16.3 Encapsulation

### Convention-Based (Not Enforced)

```python
class Pipeline:
    def __init__(self, name):
        self.name = name               # Public
        self._config = {}              # Protected (convention) — "internal use"
        self.__secret = "hidden"       # Name-mangled — harder to access

    def configure(self, **kwargs):
        self._config.update(kwargs)    # Internal method uses _config
    
    def get_secret(self):
        return self.__secret           # Accessor for mangled attribute

p = Pipeline("etl")
print(p.name)                          # "etl" — public access
print(p._config)                       # {} — accessible but "don't touch"
# print(p.__secret)                    # AttributeError!
print(p._Pipeline__secret)            # "hidden" — name mangling (but don't do this)
print(p.get_secret())                  # "hidden" — proper access
```

### Properties — Computed Attributes

```python
class DataBatch:
    def __init__(self, records):
        self._records = records
    
    @property
    def size(self):
        """Read-only computed attribute."""
        return len(self._records)
    
    @property
    def records(self):
        return self._records
    
    @records.setter
    def records(self, value):
        if not isinstance(value, list):
            raise TypeError("Records must be a list")
        self._records = value

batch = DataBatch([1, 2, 3])
print(batch.size)           # 3 (looks like attribute, but is computed)
batch.records = [4, 5]      # Setter validates input
# batch.records = "invalid" # TypeError!
```

---

## 16.4 Inheritance

```python
class BaseExtractor:
    """Base class for all data extractors."""
    
    def __init__(self, source):
        self.source = source
    
    def extract(self):
        raise NotImplementedError("Subclasses must implement extract()")
    
    def validate(self, data):
        if not data:
            raise ValueError("Extracted data is empty")
        return True

class APIExtractor(BaseExtractor):
    """Extract data from REST APIs."""
    
    def __init__(self, url, api_key):
        super().__init__(source=url)     # Call parent __init__
        self.api_key = api_key
    
    def extract(self):                    # Override abstract method
        response = requests.get(self.source, headers={"Authorization": self.api_key})
        data = response.json()
        self.validate(data)              # Inherited method
        return data

class DatabaseExtractor(BaseExtractor):
    """Extract data from databases."""
    
    def __init__(self, connection_string, query):
        super().__init__(source=connection_string)
        self.query = query
    
    def extract(self):
        conn = connect(self.source)
        data = conn.execute(self.query).fetchall()
        self.validate(data)
        return data

# Polymorphism — same interface, different implementations
extractors = [
    APIExtractor("https://api.example.com/data", "key123"),
    DatabaseExtractor("postgresql://...", "SELECT * FROM users"),
]

for extractor in extractors:
    data = extractor.extract()     # Each uses its own implementation
```

---

## 16.5 Composition Over Inheritance

```python
# ✅ COMPOSITION — "has-a" relationship (PREFERRED)
class DataPipeline:
    def __init__(self, extractor, transformer, loader):
        self.extractor = extractor       # Has-an extractor
        self.transformer = transformer   # Has-a transformer
        self.loader = loader             # Has-a loader
    
    def run(self):
        raw = self.extractor.extract()
        clean = self.transformer.transform(raw)
        self.loader.load(clean)

# Flexible — swap components easily
pipeline = DataPipeline(
    extractor=APIExtractor("https://api.com/data", "key"),
    transformer=DataCleaner(),
    loader=WarehouseLoader("postgresql://..."),
)

# ❌ DEEP INHERITANCE — rigid, fragile
class BaseProcessor:
    pass
class DataProcessor(BaseProcessor):
    pass
class CleaningProcessor(DataProcessor):
    pass
class APICleaningProcessor(CleaningProcessor):  # 4 levels deep — bad!
    pass
```

**Rule of Thumb**: Prefer composition. Use inheritance only for genuine "is-a" relationships with shared behavior.

---

## 16.6 Dunder (Magic) Methods

### Most Important Dunder Methods

| Method | Purpose | Triggered By |
|---|---|---|
| `__init__` | Constructor | `MyClass()` |
| `__repr__` | Official string repr | `repr(obj)`, debugger |
| `__str__` | User-friendly string | `str(obj)`, `print(obj)` |
| `__len__` | Length | `len(obj)` |
| `__getitem__` | Index access | `obj[key]` |
| `__setitem__` | Index assignment | `obj[key] = value` |
| `__contains__` | Membership | `item in obj` |
| `__iter__` | Iteration | `for x in obj` |
| `__eq__` | Equality | `obj1 == obj2` |
| `__lt__`, `__gt__` | Ordering | `obj1 < obj2` |
| `__add__` | Addition | `obj1 + obj2` |
| `__hash__` | Hashing | `hash(obj)`, set/dict key |
| `__call__` | Callable | `obj()` |
| `__enter__`, `__exit__` | Context manager | `with obj:` |
| `__bool__` | Boolean conversion | `if obj:` |

### Example: Custom Data Container

```python
class RecordSet:
    """A custom collection of data records."""
    
    def __init__(self, records=None):
        self._records = list(records) if records else []
    
    def __len__(self):
        return len(self._records)
    
    def __getitem__(self, index):
        return self._records[index]
    
    def __iter__(self):
        return iter(self._records)
    
    def __contains__(self, item):
        return item in self._records
    
    def __repr__(self):
        return f"RecordSet({self._records!r})"
    
    def __bool__(self):
        return len(self._records) > 0
    
    def __add__(self, other):
        return RecordSet(self._records + other._records)

# Usage — behaves like a built-in collection
rs = RecordSet([{"id": 1}, {"id": 2}, {"id": 3}])
print(len(rs))              # 3
print(rs[0])                # {"id": 1}
print(rs[1:])               # [{"id": 2}, {"id": 3}]
for record in rs:
    print(record)
if rs:
    print("Not empty")
```

---

## 16.7 Dataclasses (Python 3.7+)

### Formal Definition

**Dataclasses** automatically generate `__init__`, `__repr__`, `__eq__`, and optionally other dunder methods, reducing boilerplate for classes that primarily hold data.

```python
from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime

@dataclass
class PipelineRecord:
    id: int
    name: str
    value: float
    timestamp: datetime = field(default_factory=datetime.now)
    tags: list = field(default_factory=list)    # Mutable default — safe!
    source: Optional[str] = None

# Auto-generated __init__, __repr__, __eq__
r1 = PipelineRecord(1, "temperature", 23.5)
r2 = PipelineRecord(1, "temperature", 23.5)
print(r1)              # PipelineRecord(id=1, name='temperature', value=23.5, ...)
print(r1 == r2)        # True (auto __eq__ compares all fields)
```

### Frozen Dataclasses (Immutable)

```python
@dataclass(frozen=True)
class Config:
    host: str
    port: int
    database: str

config = Config("localhost", 5432, "analytics")
# config.host = "other"     # FrozenInstanceError!
# Can be used as dict key or set element (hashable)
```

### Dataclass vs Regular Class vs NamedTuple

| Feature | Regular Class | `@dataclass` | `NamedTuple` |
|---|---|---|---|
| Auto `__init__` | ❌ Manual | ✅ | ✅ |
| Auto `__repr__` | ❌ Manual | ✅ | ✅ |
| Auto `__eq__` | ❌ Manual | ✅ | ✅ |
| Mutable | ✅ | ✅ (or frozen) | ❌ |
| Default values | ✅ | ✅ | ✅ |
| Methods | ✅ | ✅ | Limited |
| Inheritance | ✅ | ✅ | Limited |
| Memory | More | More | Less |

---

## Summary

| Concept | Key Takeaway |
|---|---|
| **Classes** | Blueprints; class attrs shared, instance attrs unique |
| **Methods** | Instance (`self`), class (`cls`), static (none) |
| **Properties** | Computed attributes with getter/setter validation |
| **Inheritance** | "is-a" relationship; use `super()` to call parent |
| **Composition** | "has-a" relationship; preferred over deep inheritance |
| **Dunder methods** | Define how objects behave with operators and built-ins |
| **Dataclasses** | Auto-generate boilerplate for data-holding classes |

## Practice Problems

1. `@dataclass` `OrderLine` with `order_id`, `qty`, `unit_price`, property `total`.  
2. `Validator` base class + `EmailValidator` subclass.  
3. Composition: `OrderService` holds `Validator` + `OrderRepository` with `.create_order(data)`.  

---

## Data Engineering Connections

- **Service classes** encapsulate business rules (`OrderService.create`).
- **Repository classes** encapsulate DB access (`OrderRepository.save`).
- **Dataclasses** model request/response DTOs before Pydantic.
- **Composition over inheritance**: `PaymentService` *has-a* `StripeClient`, not *is-a*.

---

## Data Engineering Interview Perspective

**Beginner:** Class vs instance attributes?  
**Intermediate:** Composition vs inheritance for a `UserService`?  
**Advanced:** When use `@dataclass(frozen=True)` in APIs?  
**Answer:** Immutable DTOs prevent accidental mutation across request handling layers.

---

## Production Notes

- Deep inheritance trees in services become untestable — prefer small composable classes.
- `@dataclass` `OrderLine` is your domain model before SQLAlchemy ORM mapping.
- `__repr__` on domain objects saves hours in production log debugging.

---

## Future Relevance

| Pattern | Framework mapping |
|---------|-------------------|
| Service layer | FastAPI router calls `OrderService` |
| Repository | SQLAlchemy session behind `OrderRepository` |
| `@dataclass` | Precursor to Pydantic `BaseModel` |
| Composition | Dependency injection in FastAPI `Depends()` |

---

## What's Next

**Part 17: Functional Python** — function-based services without classes.

---

## Revision Checklist

- [ ] Can you explain class vs instance attributes?
- [ ] Can you use `@classmethod`, `@staticmethod`, and `@property`?
- [ ] Can you implement inheritance with `super()`?
- [ ] Can you explain when to prefer composition over inheritance?
- [ ] Can you implement key dunder methods (`__repr__`, `__len__`, `__iter__`, etc.)?
- [ ] Can you use `@dataclass` with `field()` and frozen mode?
- [ ] Can you design a class hierarchy for a data engineering service (repository, service, validator)?

---




# Part 17: Functional Python

> **After Part 16** you know classes. Many pipelines are **pipelines of functions** — map, filter, reduce, and composition mirror Spark and Unix thinking.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Functions, lambdas, closures | 10 |
| Comprehensions and generators | 11–12 |

---

## Learning Objectives

1. Use `map`, `filter`, `reduce` and know when comprehensions win  
2. Compose functions for ETL stages  
3. Write **higher-order functions**  
4. Connect functional style to **PySpark** transforms (**Part 23**)  
5. Build a small NexusMart transform pipeline with `functools.reduce`  

---

## 17.1 `map()`

### Formal Definition

`map(function, iterable)` applies a function to every element of an iterable, returning a **lazy iterator**.

```python
# Apply transformation to every element
numbers = [1, 2, 3, 4, 5]
squared = map(lambda x: x**2, numbers)
print(list(squared))    # [1, 4, 9, 16, 25]

# map with multiple iterables
a = [1, 2, 3]
b = [10, 20, 30]
sums = list(map(lambda x, y: x + y, a, b))    # [11, 22, 33]

# map with named function
def clean_name(name):
    return name.strip().title()

raw_names = ["  alice  ", "BOB  ", "  charlie"]
clean_names = list(map(clean_name, raw_names))  # ['Alice', 'Bob', 'Charlie']
```

### `map()` vs List Comprehension

```python
# These are equivalent:
list(map(str.upper, words))              # Functional
[w.upper() for w in words]              # Comprehension — usually preferred

# map is cleaner when you already have a named function
list(map(int, string_numbers))           # Cleaner: map(int, ...)
[int(x) for x in string_numbers]        # Noisier
```

---

## 17.2 `filter()`

### Formal Definition

`filter(function, iterable)` returns a lazy iterator of elements for which the function returns truthy.

```python
numbers = [1, -2, 3, -4, 5, -6]
positives = list(filter(lambda x: x > 0, numbers))   # [1, 3, 5]

# filter with None — removes falsy values
mixed = [0, 1, '', 'hello', None, True, [], [1]]
truthy = list(filter(None, mixed))       # [1, 'hello', True, [1]]

# Equivalent comprehension (usually preferred)
positives = [x for x in numbers if x > 0]
```

---

## 17.3 `reduce()`

### Formal Definition

`reduce(function, iterable, initializer)` applies a function cumulatively to elements, reducing the iterable to a single value.

```python
from functools import reduce

# Sum of all elements
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda acc, x: acc + x, numbers)     # 15

# How it works step by step:
# Step 1: acc=1, x=2 → 3
# Step 2: acc=3, x=3 → 6
# Step 3: acc=6, x=4 → 10
# Step 4: acc=10, x=5 → 15

# With initializer
total = reduce(lambda acc, x: acc + x, numbers, 100)  # 115

# Practical: flatten list of lists
nested = [[1, 2], [3, 4], [5]]
flat = reduce(lambda acc, x: acc + x, nested, [])     # [1, 2, 3, 4, 5]

# Practical: build dict from pairs
pairs = [("a", 1), ("b", 2), ("c", 3)]
d = reduce(lambda acc, pair: {**acc, pair[0]: pair[1]}, pairs, {})
# {'a': 1, 'b': 2, 'c': 3}
```

### When to Use `reduce()` vs Built-ins

```python
# ❌ Don't use reduce when a built-in exists
reduce(lambda a, b: a + b, numbers)    # Use sum(numbers)
reduce(lambda a, b: a if a > b else b, numbers)  # Use max(numbers)

# ✅ Use reduce for custom aggregations
reduce(lambda acc, r: acc | r['tags'], records, set())  # Collect all tags
```

---

## 17.4 Higher-Order Functions

### Formal Definition

A **higher-order function** is a function that takes a function as an argument OR returns a function as a result.

```python
# Takes function as argument
def apply_to_all(func, data):
    return [func(item) for item in data]

apply_to_all(str.upper, ["hello", "world"])   # ["HELLO", "WORLD"]

# Returns function
def make_validator(min_val, max_val):
    def validate(value):
        return min_val <= value <= max_val
    return validate

is_valid_age = make_validator(0, 120)
is_valid_score = make_validator(0, 100)

is_valid_age(25)       # True
is_valid_score(150)    # False
```

---

## 17.5 Functional Pipelines

```python
from functools import reduce

def pipeline(*functions):
    """Create a pipeline that applies functions left to right."""
    def pipe(data):
        return reduce(lambda result, func: func(result), functions, data)
    return pipe

# Define individual transformations
def extract_names(records):
    return [r['name'] for r in records]

def clean_names(names):
    return [n.strip().title() for n in names]

def remove_duplicates(names):
    return list(dict.fromkeys(names))

def sort_names(names):
    return sorted(names)

# Compose into pipeline
process_names = pipeline(
    extract_names,
    clean_names,
    remove_duplicates,
    sort_names,
)

records = [
    {"name": "  alice  "}, {"name": "BOB"}, 
    {"name": "  alice"}, {"name": "charlie"},
]
result = process_names(records)   # ['Alice', 'Bob', 'Charlie']
```

### Data Engineering: ETL Pipeline

```python
def create_etl_pipeline(source_config, dest_config):
    """Build a functional ETL pipeline."""
    
    def extract(config):
        def _extract(_):
            return read_from_source(config)
        return _extract
    
    def transform(rules):
        def _transform(records):
            result = records
            for rule in rules:
                result = [rule(r) for r in result if r is not None]
            return result
        return _transform
    
    def load(config):
        def _load(records):
            write_to_dest(config, records)
            return len(records)
        return _load
    
    return pipeline(
        extract(source_config),
        transform([clean_record, validate_record, enrich_record]),
        load(dest_config),
    )
```

---

## Summary

| Function | Purpose | Returns | Preferred Alternative |
|---|---|---|---|
| `map()` | Transform each element | Lazy iterator | List comprehension |
| `filter()` | Keep elements matching predicate | Lazy iterator | List comprehension with `if` |
| `reduce()` | Aggregate to single value | Single value | Built-in (`sum`, `max`) when possible |

## Worked Example: Functional NexusMart Revenue

```python
from functools import reduce
from nexusmart import ORDERS

def is_completed(o):
    return o["status"] == "completed"

def line_total(o):
    return o["qty"] * o["unit_price"]

completed = filter(is_completed, ORDERS)
totals = map(line_total, completed)
revenue = reduce(lambda a, b: a + b, totals, 0.0)
```

Prefer `sum(...)` here in production — `reduce` teaches the aggregation pattern Spark uses.

---

## Practice Problems

1. `map(str.upper, names)` vs comprehension — when equal?  
2. Compose `strip → title → lower_email` with one nested call or `pipe` helper.  
3. `filter` orders with `unit_price > 100`.  
4. `reduce` to find max order line total.  

---

## What's Next

**Part 18: Memory and Performance** — Big-O and when structures matter.

---

## Revision Checklist

- [ ] Can you use `map()`, `filter()`, `reduce()` with examples?
- [ ] Can you explain when comprehensions are preferred over `map`/`filter`?
- [ ] Can you build a functional pipeline composing multiple functions?
- [ ] Can you write higher-order functions (accept/return functions)?
- [ ] Can you explain what "first-class functions" means practically?

---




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




# Part 20: Data Engineering Python

> **Capstone for pure Python.** You combine Parts 0–19 into **production-style data engineering logic** on NexusMart — parse inputs, validate, transform, persist, log, and test — the same stages every API service runs before you add FastAPI or Django.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| All prior parts | 0–19 |
| NexusMart data | 0 |

---

## Learning Objectives

1. Structure data engineering work as **pure stages** with clear contracts (repository → service → handler mindset)  
2. Validate request/schema and row-level business rules  
3. Configure **logging** for operations and incident response  
4. Handle errors without silent data loss or ambiguous API failures  
5. Deliver a **mini project** ready for portfolio / data engineering intern interviews  

---

## 20.1 Processing CSV Uploads (Bulk Import Path)

Many data pipelines accept CSV uploads (admin imports, legacy integrations). Same patterns as API bodies — stream, clean, validate, persist.

```python
import csv
from pathlib import Path
from datetime import datetime

def process_csv_import(input_path, output_path):
    """Bulk import: stream CSV rows through clean → validate → write."""
    
    def read_csv(path):
        """Generator: yield records one at a time (memory efficient)."""
        with open(path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                yield row
    
    def clean_record(record):
        """Normalize a single row for persistence."""
        return {
            'customer_id': int(record['id']),
            'name': record['name'].strip().title(),
            'email': record['email'].strip().lower(),
            'amount': round(float(record['amount'].replace(',', '').replace('$', '')), 2),
            'date': datetime.strptime(record['date'], '%m/%d/%Y').strftime('%Y-%m-%d'),
            'processed_at': datetime.now().isoformat(),
        }
    
    def validate_record(record):
        """Return record if valid, None otherwise (quarantine path)."""
        if record['amount'] <= 0:
            return None
        if '@' not in record['email']:
            return None
        return record
    
    # Stages: read → clean → validate → write (lazy generators between stages)
    raw = read_csv(input_path)
    cleaned = (clean_record(r) for r in raw)
    valid = (r for r in (validate_record(r) for r in cleaned) if r is not None)
    
    count = 0
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = None
        for record in valid:
            if writer is None:
                writer = csv.DictWriter(f, fieldnames=record.keys())
                writer.writeheader()
            writer.writerow(record)
            count += 1
    
    print(f"Imported {count} records → {output_path}")
    return count
```

**Data Engineering connection:** this is what runs behind `POST /admin/import` before rows hit PostgreSQL — often in a background worker, not the request thread.

---

## 20.2 Processing JSON API Payloads

```python
import json
from pathlib import Path

def process_json_api_response(input_path, output_path):
    """Process JSON from an external API (payment gateway, shipping provider)."""
    
    with open(input_path, encoding='utf-8') as f:
        api_response = json.load(f)
    
    def flatten_record(record, prefix=''):
        """Flatten nested JSON for flat DB columns or search indexing."""
        flat = {}
        for key, value in record.items():
            full_key = f"{prefix}_{key}" if prefix else key
            if isinstance(value, dict):
                flat.update(flatten_record(value, full_key))
            elif isinstance(value, list):
                flat[full_key] = json.dumps(value)
            else:
                flat[full_key] = value
        return flat
    
    records = api_response.get('data', [])
    flattened = [flatten_record(r) for r in records]
    
    # NDJSON: one record per line — common for webhooks and event logs
    with open(output_path, 'w', encoding='utf-8') as f:
        for record in flattened:
            f.write(json.dumps(record, ensure_ascii=False, default=str) + '\n')
    
    return len(flattened)
```

**Data Engineering connection:** external APIs return nested JSON; your service layer flattens or maps into domain models before persistence.

---

## 20.3 Input Normalization (Service Layer Utilities)

```python
import re
from datetime import datetime

class InputNormalizer:
    """Reusable normalization — same role as Pydantic validators, in pure Python."""
    
    @staticmethod
    def clean_string(value, default=''):
        if value is None:
            return default
        if not isinstance(value, str):
            return str(value)
        return value.strip()
    
    @staticmethod
    def clean_numeric(value, default=0.0):
        if value is None:
            return default
        try:
            cleaned = str(value).replace(',', '').replace('$', '').replace('%', '').strip()
            return float(cleaned)
        except (ValueError, TypeError):
            return default
    
    @staticmethod
    def clean_date(value, formats=None, default=None):
        if not value:
            return default
        formats = formats or ['%Y-%m-%d', '%m/%d/%Y', '%d-%m-%Y', '%Y-%m-%dT%H:%M:%S']
        for fmt in formats:
            try:
                return datetime.strptime(str(value).strip(), fmt).strftime('%Y-%m-%d')
            except ValueError:
                continue
        return default
    
    @staticmethod
    def clean_email(value):
        if not value or not isinstance(value, str):
            return None
        email = value.strip().lower()
        if re.match(r'^[\w.+-]+@[\w-]+\.[\w.]+$', email):
            return email
        return None
    
    @staticmethod
    def clean_phone(value):
        if not value:
            return None
        digits = re.sub(r'\D', '', str(value))
        if len(digits) == 10:
            return f"+1{digits}"
        if len(digits) == 11 and digits[0] == '1':
            return f"+{digits}"
        return digits if digits else None
```

---

## 20.4 Request / Record Validation

```python
from dataclasses import dataclass, field
from typing import Optional
import re

@dataclass
class ValidationResult:
    is_valid: bool
    errors: list = field(default_factory=list)

class SchemaValidator:
    """Validate dict payloads — precursor to Pydantic models."""
    
    def __init__(self, schema):
        self.schema = schema
    
    def validate(self, record):
        errors = []
        
        for field_name, rules in self.schema.items():
            value = record.get(field_name)
            
            if rules.get('required') and (value is None or value == ''):
                errors.append(f"Missing required field: {field_name}")
                continue
            
            if value is None:
                continue
            
            expected_type = rules.get('type')
            if expected_type and not isinstance(value, expected_type):
                try:
                    expected_type(value)
                except (ValueError, TypeError):
                    errors.append(f"Invalid type for {field_name}: expected {expected_type.__name__}")
            
            if 'min' in rules and value < rules['min']:
                errors.append(f"{field_name} below minimum: {value} < {rules['min']}")
            if 'max' in rules and value > rules['max']:
                errors.append(f"{field_name} above maximum: {value} > {rules['max']}")
            
            if 'pattern' in rules and not re.match(rules['pattern'], str(value)):
                errors.append(f"{field_name} doesn't match pattern: {rules['pattern']}")
        
        unexpected = set(record.keys()) - set(self.schema.keys())
        if unexpected:
            errors.append(f"Unexpected fields: {unexpected}")
        
        return ValidationResult(is_valid=len(errors) == 0, errors=errors)

# Usage — order creation endpoint body
schema = {
    'id': {'required': True, 'type': int},
    'name': {'required': True, 'type': str},
    'email': {'required': True, 'type': str, 'pattern': r'^[\w.+-]+@[\w-]+\.[\w.]+$'},
    'qty': {'required': True, 'type': int, 'min': 1},
    'unit_price': {'required': True, 'type': float, 'min': 0},
}

validator = SchemaValidator(schema)
result = validator.validate({"id": 1, "name": "Alice", "email": "alice@example.com", "qty": 2, "unit_price": 29.99})
print(result.is_valid)    # True
```

**Data Engineering mapping:** invalid → HTTP 422 with `errors` list; valid → service layer persists.

---

## 20.5 Service Layer Architecture

Same separation as ETL, reframed for data pipelines: **fetch → transform → persist**.

```python
import logging
from datetime import datetime
from abc import ABC, abstractmethod

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

class DataSource(ABC):
    @abstractmethod
    def fetch(self):
        pass

class Transformer(ABC):
    @abstractmethod
    def transform(self, data):
        pass

class Repository(ABC):
    @abstractmethod
    def save(self, data):
        pass

class OrderService:
    """Production-style service orchestration (pure Python, no framework)."""
    
    def __init__(self, name, source, transformers, repository):
        self.name = name
        self.source = source
        self.transformers = transformers
        self.repository = repository
        self.metrics = {
            'fetched': 0, 'transformed': 0, 'saved': 0,
            'errors': 0, 'start_time': None, 'end_time': None,
        }
    
    def run(self):
        self.metrics['start_time'] = datetime.now()
        logger.info(f"Service '{self.name}' started")
        
        try:
            logger.info("Fetching data...")
            data = self.source.fetch()
            self.metrics['fetched'] = len(data) if hasattr(data, '__len__') else -1
            
            logger.info("Transforming...")
            for transformer in self.transformers:
                data = transformer.transform(data)
            self.metrics['transformed'] = len(data) if hasattr(data, '__len__') else -1
            
            logger.info("Persisting...")
            saved_count = self.repository.save(data)
            self.metrics['saved'] = saved_count
            
        except Exception as e:
            self.metrics['errors'] += 1
            logger.error(f"Service failed: {e}")
            raise
        finally:
            self.metrics['end_time'] = datetime.now()
            duration = (self.metrics['end_time'] - self.metrics['start_time']).total_seconds()
            logger.info(f"Service completed in {duration:.2f}s | Metrics: {self.metrics}")
```

| ETL name | Data Engineering name | Role |
|----------|--------------|------|
| Extract | Fetch / Repository.read | Get data from DB, file, or external API |
| Transform | Service / Serializer | Business rules, normalization |
| Load | Repository.save | Persist to DB, cache, or queue |

---

## 20.6 Logging for Production Services

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.FileHandler('service.log'),
        logging.StreamHandler(),
    ]
)

logger = logging.getLogger('nexusmart.orders')

logger.info("Order sync started")
logger.info(f"Processing {count} orders")
logger.warning(f"Missing field 'email' in order {order_id}")
logger.error(f"Failed to persist order: {e}")
logger.debug(f"Order payload: {record}")

def log_service_metrics(name, fetched, saved, errors, duration):
    logger.info(
        f"SERVICE_COMPLETE | name={name} | fetched={fetched} | "
        f"saved={saved} | errors={errors} | duration_sec={duration:.2f}"
    )
```

Structured logs feed Datadog, CloudWatch, or ELK — searchable by `order_id`, `user_id`, `status_code`.

---

## 20.7 Writing Production-Ready Data Engineering Python

### Checklist for Production Code

| Category | Practice |
|---|---|
| **Error Handling** | Specific exceptions; map to HTTP status; retry only transient failures |
| **Logging** | Structured logs; request/job correlation id; no secrets in logs |
| **Configuration** | Environment variables; no hardcoded DB URLs |
| **Testing** | Unit-test service functions with dict fixtures; integration tests for DB |
| **Documentation** | Docstrings, type hints, OpenAPI-ready schemas |
| **Idempotency** | Safe replays for webhooks and background jobs |
| **Monitoring** | Alert on error rate; validate row counts after bulk imports |

```python
import os
from dataclasses import dataclass

@dataclass
class ServiceConfig:
    """12-factor configuration from environment."""
    source_path: str = os.getenv('SOURCE_PATH', 'data/input.csv')
    output_path: str = os.getenv('OUTPUT_PATH', 'data/output.jsonl')
    batch_size: int = int(os.getenv('BATCH_SIZE', '1000'))
    max_retries: int = int(os.getenv('MAX_RETRIES', '3'))
    error_threshold: float = float(os.getenv('ERROR_THRESHOLD', '0.05'))
    log_level: str = os.getenv('LOG_LEVEL', 'INFO')
    output_dir: str = os.getenv('OUTPUT_DIR', 'output')
```

---

## Summary

| Concept | Key Takeaway |
|---|---|
| **CSV import** | Stream with generators; validate before persist |
| **JSON processing** | Flatten nested API responses; NDJSON for events |
| **Normalization** | Reusable cleaners — precursor to Pydantic |
| **Validation** | Schema checks → 422-style errors in APIs |
| **Service architecture** | Fetch → transform → save with logging and metrics |
| **Production code** | Env config, structured logging, idempotent writes |

---

## NexusMart Capstone Projects (Data Engineering Path)

Complete **at least Project 1** before Part 21. Use `nexusmart.py` and pure Python only (no FastAPI yet — that is Part 21).

### Project 1 — Order Report Service (Beginner)

| Deliverable | Requirement |
|-------------|-------------|
| `reports/revenue_by_customer.csv` | Columns: `customer_name`, `total_revenue` (completed orders only) |
| `reports/summary.json` | `order_count`, `customer_count`, `total_revenue` |
| Logging | INFO line per service stage |

**Rubric:** David/Eve have $0 revenue; Alice > Bob; cancelled/pending excluded.  
**Interview story:** "I built the service layer that powers a reporting endpoint."

### Project 2 — Validation & Quarantine API Logic (Intermediate)

| Deliverable | Requirement |
|-------------|-------------|
| `output/valid_orders.jsonl` | One JSON object per line |
| `output/quarantine.jsonl` | `{line, reason, raw}` for invalid rows |
| Validation | `qty > 0`, `unit_price >= 0`, known `status` |

Feed a dirty CSV derived from `ORDERS`.  
**Interview story:** "Invalid payloads go to quarantine — same pattern as 422 + dead-letter queue."

### Project 3 — Idempotent Nightly Sync Job (Advanced)

| Deliverable | Requirement |
|-------------|-------------|
| `output/dt=YYYY-MM-DD/orders.jsonl` | Overwrite partition for `dt` only |
| CLI | `python sync_orders.py --dt 2026-01-15` |
| Re-run safety | Second run replaces same partition, no duplicates |

**Rubric:** Document idempotency in module docstring; use `pathlib`; env-based `OUTPUT_DIR`.  
**Interview story:** "Background job safe to retry — critical for webhooks and cron."

Solutions and hints: PRACTICE_SOLUTIONS.md.

---

## Data Engineering Connections

This chapter is the **glue** between language mastery and framework work:

- Handlers stay thin; **service functions** own business logic.
- **Repositories** own persistence (file, DB, cache).
- **Validators** return structured errors — same contract as HTTP 422.
- **Generators** keep bulk imports memory-safe in workers.
- **Idempotency** is non-negotiable for webhooks, queue consumers, and cron.

---

## Data Engineering Interview Perspective

**Beginner:** What are the three layers in a typical Python data engineering?  
**Answer:** Handler (HTTP) → Service (business rules) → Repository (data access). This chapter implements service + repository in pure Python.

**Intermediate:** Why use generators in a CSV import instead of `read()`?  
**Answer:** Constant memory; worker won't OOM on large uploads; can process row-by-row with backpressure.

**Advanced:** How do you make a nightly sync idempotent?  
**Answer:** Partition by date; overwrite partition on re-run; track processed ids in a set or DB unique constraint.

---

## Production Notes

- Never log passwords, tokens, or full credit card payloads.
- **Error threshold:** abort bulk import if >5% rows invalid — prevents poisoning production DB.
- **Quarantine files** are your dead-letter queue before you adopt SQS/Kafka.
- Service metrics (`fetched`, `saved`, `errors`, `duration`) become dashboards later.

---

## Future Relevance

| Next tool | This chapter prepares you for |
|-----------|------------------------------|
| **FastAPI** | Pydantic replaces `SchemaValidator`; `Depends()` injects services |
| **Django** | Serializers + `Model.objects.bulk_create()` |
| **PostgreSQL** | Repository.save → SQLAlchemy session commit |
| **Redis** | Cache normalized payloads; idempotency key store |
| **Celery** | `OrderService.run()` becomes a `@shared_task` |
| **Docker** | `ServiceConfig` from env vars — 12-factor apps |

---

## Practice Problems (Capstone)

1. **NexusMart revenue report:** completed orders → CSV + summary log line count.  
2. **Quarantine file:** invalid rows → `quarantine.jsonl` with line number and reason.  
3. **Idempotent sync:** overwrite `output/dt=YYYY-MM-DD/` only.  
4. **Unit-test** `validate_order` and `line_total` without HTTP or database.  

---

## What's Next

**Part 21: Python Before FastAPI** — checklist before `from fastapi import FastAPI`.

---

## Revision Checklist

- [ ] Can you build a streaming CSV import with generators?
- [ ] Can you flatten nested JSON API responses?
- [ ] Can you implement normalization and validation classes?
- [ ] Can you design a service with fetch → transform → save and proper error handling?
- [ ] Can you use Python logging with structured metrics?
- [ ] Can you configure services via environment variables?
- [ ] Can you explain idempotency for a webhook or cron job?

---




# Part 21: Python Before Pandas

> **After Parts 0–20** you can write production-style data engineering logic in pure Python. **FastAPI** (or Django) is next — but only if these concepts are automatic. This chapter maps handbook topics to web framework behavior so routing, validation, and dependencies feel predictable, not magical.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| All core language parts | 0–14 |
| Generators and lazy pipelines | 12 |
| NexusMart data engineering capstone | 20 |

**Not in this chapter:** Full FastAPI/Django tutorial (use framework docs after this checklist).

---

## Learning Objectives

1. Map Python types to **Pandas dtypes**  
2. Explain why `read_csv` infers types and where **NaN** appears  
3. Relate **boolean indexing** to Python masks  
4. Know when **vectorization** replaces `apply` and loops  
5. Pass the **mastery checklist** before installing Pandas  

---

## 1. Data Types and Type Coercion

### Mental Models

> ⚠ **Wrong:** "Pandas columns are Python lists."  
> ✅ **Correct:** "Each column is a **NumPy-backed array** (or extension dtype) with one dtype per column."

| Python | Typical Pandas dtype | Gotcha |
|--------|---------------------|--------|
| `int` | `int64` | Missing values force `float64` (NaN) |
| `float` | `float64` | Same as Python float rules |
| `str` | `object` or `string` | `object` is pointers to str |
| `bool` | `bool` | |
| `None` | `NaN` in numeric columns | |
| `datetime` | `datetime64[ns]` | Timezone handling is separate |

```python
# Why this surprises beginners
import pandas as pd
# Column [1, 2, None] becomes float64 with NaN — int column "broken" by one null
```

**Handbook link:** Part 4 (`None` vs falsy), Part 4 float/NaN.

---

## 2. Dictionaries → DataFrames

A DataFrame is logically a **dict of equal-length columns**:

```python
data = {
    "name": ["Alice", "Bob", "Charlie"],
    "age": [30, 25, 35],
    "city": ["NYC", "London", "Tokyo"],
}
# pd.DataFrame(data)

# Series = one column = index + values (like a dict)
```

**Handbook link:** Part 7 dict comprehensions, `defaultdict` grouping.

### Worked Example: NexusMart as DataFrame-shaped dict

```python
from nexusmart import CUSTOMERS, ORDERS

# Column-oriented from list of dicts (what pd.DataFrame(ORDERS) does internally)
order_ids = [o["order_id"] for o in ORDERS]
statuses = [o["status"] for o in ORDERS]
```

---

## 3. Indexing and Slicing

| Python | Pandas |
|--------|--------|
| `lst[1:4]` — stop **exclusive** | `.iloc[1:4]` — same |
| `lst[-1]` | `.iloc[-1]` |
| N/A (no labels) | `.loc["row_label"]` — label-based, **inclusive** end in slices |

```python
lst = [10, 20, 30, 40, 50]
lst[1:3]    # [20, 30]

# Pandas .loc["a":"c"] includes "c" — different from iloc!
```

**Handbook link:** Part 7 sequences; Part 6 string slicing.

---

## 4. Boolean Indexing

```python
data = [10, 25, 30, 15, 40]
mask = [x > 20 for x in data]
filtered = [x for x, m in zip(data, mask) if m]

# Pandas: df[df["age"] > 20]
# Same mask idea — True rows kept
```

**Handbook link:** Part 11 comprehensions; Part 5 `and` short-circuit.

---

## 5. Functions as First-Class Objects

```python
def clean(value):
    return value.strip().title()

# Pandas: df["name"].apply(clean)  — row/column-wise Python call (slow at scale)
# Prefer vectorized: df["name"].str.strip().str.title()
```

**Handbook link:** Part 10 functions; Part 6 string methods → `.str` accessor.

---

## 6. String Methods → `.str`

| Python | Pandas |
|--------|--------|
| `s.upper()` | `df["col"].str.upper()` |
| `s.split(",")` | `df["col"].str.split(",")` |
| `"x" in s` | `df["col"].str.contains("x")` |

**Handbook link:** Part 6 full string chapter.

---

## 7. Missing Data: None vs NaN vs NaT

```python
import math
math.isnan(float("nan"))           # True
float("nan") == float("nan")       # False

# Pandas: pd.isna(x), df.dropna(), df.fillna()
```

**Handbook link:** Part 4 None semantics; Part 4 float NaN.

---

## 8. Comprehensions vs Vectorization

| Approach | When |
|----------|------|
| List comp / loop | Small data, learning, custom logic |
| Pandas vectorized | Whole column math — **100×+ faster** |
| `df.apply` | Last resort — still Python per row |

```python
# ❌ Slow in Pandas
# for i, row in df.iterrows():
#     df.at[i, "total"] = row["price"] * row["qty"]

# ✅ Vectorized
# df["total"] = df["price"] * df["qty"]
```

**Handbook link:** Parts 9, 11, 12.

---

## 9. Iteration Protocol

| Pattern | Pandas |
|---------|--------|
| `for x in iterable` | `for col in df` → column names |
| Generator pipeline | Chunked read: `pd.read_csv(..., chunksize=10000)` |

**Handbook link:** Part 12 generators; Part 14 chunked files.

---

## 10. File I/O

| Pure Python (handbook) | Pandas wrapper |
|------------------------|----------------|
| `csv.DictReader` | `pd.read_csv` |
| `json.load` | `pd.read_json` |
| NDJSON line loop | `pd.read_json(lines=True)` |
| write CSV | `df.to_csv` |

**Handbook link:** Part 14.

---

## Bridge Lab: Re-do NexusMart Without Pandas

Before `pip install pandas`, ensure you can:

1. Load `ORDERS` from `nexusmart.py`  
2. Compute revenue by customer with dict lookup (**Part 7**)  
3. Filter `completed` with list comp or generator (**Part 11**)  
4. Write results to `revenue_report.csv` with `csv.DictWriter` (**Part 14**)  
5. Log row counts with `logging` (**Part 20**)  

Then install Pandas and reimplement in **≤ 10 lines** — you will feel the abstraction.

---

## Mastery Checklist (Required Before Pandas)

- [ ] **Data types:** Convert int/float/str/bool; explain NaN in integer columns  
- [ ] **Dictionaries:** Build, merge, nest; dict comp for lookups  
- [ ] **Slicing:** `start:stop:step`, negative indices, exclusive end  
- [ ] **Boolean masks:** Build and filter with `zip` or comprehension  
- [ ] **Functions:** Pass functions to `map`; write decorators  
- [ ] **Strings:** `strip`, `split`, `replace`, f-strings, regex basics  
- [ ] **None/NaN:** `is None` vs falsy; `math.isnan`  
- [ ] **Comprehensions:** List, dict, set; generator inside `sum()`  
- [ ] **Files:** Read/write CSV and JSON with encoding  
- [ ] **Generators:** Chain lazy stages; explain one-shot iterators  

---

## Practice Problems

1. Given `ORDERS`, produce a list of dicts `{"order_id", "line_total"}` for completed rows only.  
2. Explain why `pd.read_csv` might read `customer_id` as `float64`.  
3. Write boolean mask logic in pure Python equivalent to `df[df["status"] == "completed"]`.  
4. Name three operations that should **never** use `iterrows` on 10M rows.  

---

## Interview Questions

**Beginner:** What is a DataFrame conceptually? — Dict-like column store with aligned index.  

**Intermediate:** Why does `apply` slow down? — Python callback per row; GIL; no vectorization.  

**Advanced:** When is Pandas the wrong tool? — Very large data (Spark), streaming (generators/Kafka), simple CLI scripts (pure Python).  

---

## Professional Notes

- Learn Pandas **after** Python semantics — not instead of them.  
- Default to **vectorized** operations; profile before micro-optimizing.  
- Use **`chunksize`** for files larger than RAM — same idea as Part 12 generators.  

---

## What's Next

**Part 22: Python Before Airflow** — scheduling, idempotency, and DAG thinking.

---




# Part 22: Python Before Airflow

> **After Part 21** you are ready for web frameworks. **Background jobs** (Celery, RQ, cron workers) run Python outside the request path. Task modules are plain Python — weak Python means fragile workers and duplicate side effects.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Modules and imports | 15 |
| Decorators, `**kwargs` | 10 |
| Context managers | 14, 19 |
| `datetime`, exceptions, logging | 13, 19, 20 |
| OOP basics | 16 |

**Not in this chapter:** Airflow installation, Kubernetes executor, full operator catalog.

---

## Learning Objectives

1. Explain why **module-level code** in DAG files is dangerous  
2. Write **`@dag` / `@task`** style workflows (Airflow 2+)  
3. Pass **callables** to operators without calling them early  
4. Use **`datetime`**, **`timedelta`**, and execution context (`ds`)  
5. Design **idempotent** Python tasks that retry safely  

---

## 1. Modules and Imports

Airflow's scheduler **imports your DAG file repeatedly** to discover DAG objects. Any slow or side-effect code at import time hurts the whole scheduler.

### Mental Models

> ⚠ **Wrong:** "Code in a DAG file only runs when the task runs."  
> ✅ **Correct:** "Top-level code runs on **parse**. Put work inside `python_callable` or `@task` functions."

```python
# ❌ BAD — runs every parse
data = expensive_api_call()

# ✅ GOOD — runs only when task executes
def extract(**kwargs):
    return expensive_api_call()
```

**Handbook link:** Part 15 imports; Part 10 functions.

---

## 2. Decorators (Critical)

Airflow 2.x TaskFlow API:

```python
from airflow.decorators import dag, task
from datetime import datetime

@dag(schedule="@daily", start_date=datetime(2024, 1, 1), catchup=False)
def nexusmart_daily():
    @task()
    def extract():
        from nexusmart import ORDERS
        return ORDERS

    @task()
    def transform(orders: list):
        return [
            o for o in orders
            if o["status"] == "completed"
        ]

    @task()
    def load(completed: list):
        print(f"Loading {len(completed)} orders")

    load(transform(extract()))

nexusmart_daily()
```

**Handbook link:** Part 10 decorators, `functools.wraps`.

---

## 3. Context Managers and `with DAG(...)`

```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

with DAG("legacy_dag", start_date=datetime(2024, 1, 1), schedule="@daily") as dag:
    t1 = PythonOperator(task_id="extract", python_callable=extract_fn)
    t2 = PythonOperator(task_id="load", python_callable=load_fn)
    t1 >> t2
```

**Handbook link:** Part 14 `with open`; Part 19 context managers.

---

## 4. `datetime` and `timedelta`

```python
from datetime import datetime, timedelta

default_args = {
    "owner": "data-team",
    "start_date": datetime(2024, 1, 1),
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}
```

| Schedule | Meaning |
|----------|---------|
| `"0 6 * * *"` | Cron: daily 06:00 |
| `"@daily"` | Preset |
| `timedelta(hours=1)` | Interval (with appropriate DAG config) |

Use **timezone-aware** datetimes in production (`datetime.now(timezone.utc)`).

**Handbook link:** Part 19 datetime section.

---

## 5. Functions as Arguments (Callables)

```python
def process_data(**kwargs):
    ds = kwargs["ds"]              # logical date string 'YYYY-MM-DD'
    ti = kwargs["ti"]
    ti.xcom_push(key="count", value=42)
    return {"status": "ok"}

# Pass function object — do NOT call it here
PythonOperator(task_id="process", python_callable=process_data)
```

### Worked Example: Idempotent Daily Partition

```python
def load_partition(**kwargs):
    ds = kwargs["ds"]   # Airflow injects execution date
    path = f"/data/orders/dt={ds}/data.parquet"
    # Idempotent: overwrite partition for ds only
    write_parquet(path, fetch_orders_for_date(ds))
```

**Handbook link:** Part 20 idempotency.

---

## 6. `**kwargs` and Context

```python
def my_task(**kwargs):
    ds = kwargs["ds"]
    params = kwargs.get("params", {})
    dag_run = kwargs.get("dag_run")
    conf = (dag_run.conf or {}) if dag_run else {}
```

---

## 7. Exceptions and Logging

```python
import logging
logger = logging.getLogger(__name__)

def extract(**kwargs):
    try:
        data = fetch_api()
        logger.info("Extracted %s records", len(data))
        return data
    except ConnectionError:
        logger.exception("API down — retry")
        raise
```

| Error type | Strategy |
|------------|----------|
| Transient (network) | `raise` → Airflow retries |
| Bad row | Log + skip or quarantine |
| Fatal config | Fail fast, no retry |

**Handbook link:** Part 13 exceptions; Part 20 logging.

---

## 8. Operator Overloading (`>>`)

```python
task_a >> task_b >> task_c
task_a >> [task_b, task_c]    # fan-out
[task_a, task_b] >> task_c    # fan-in
```

Uses `__rshift__` on operators — same dunder ideas as Part 5.

---

## 9. OOP for Custom Operators

```python
from airflow.models import BaseOperator

class NexusMartExtractOperator(BaseOperator):
    def __init__(self, status_filter: str, **kwargs):
        super().__init__(**kwargs)
        self.status_filter = status_filter

    def execute(self, context):
        from nexusmart import ORDERS
        return [o for o in ORDERS if o["status"] == self.status_filter]
```

**Handbook link:** Part 16 OOP.

---

## Mastery Checklist Before Airflow

- [ ] Imports: what runs at import vs task run  
- [ ] Decorators with and without arguments  
- [ ] Context managers (`with DAG`, `with open`)  
- [ ] `datetime` / `timedelta` / timezone awareness  
- [ ] Pass callables, not `callable()` results  
- [ ] `**kwargs` for Airflow context  
- [ ] Retry-friendly exceptions + `logging`  
- [ ] Custom operator class with `execute`  
- [ ] `task_a >> task_b` dependency graph  

---

## Practice Problems

1. Write a `@task` that returns completed NexusMart order count.  
2. Explain why `df = pd.read_csv("huge.csv")` at DAG top level is harmful.  
3. Sketch idempotent load for partition `dt={{ ds }}`.  
4. When to `raise` vs return `[]` from a task?  

---

## Interview Questions

**Beginner:** What is a DAG? — Directed acyclic graph of tasks with dependencies.  

**Intermediate:** Parse time vs run time in a DAG file? — Module import vs task execution.  

**Advanced:** Idempotency in Airflow backfills? — Same logical date → same side effect.  

---

## Professional Notes

- Keep DAG files **thin** — business logic in importable package modules.  
- Use **TaskFlow** for data passing; XCom for small metadata only.  
- Set `catchup=False` until you understand backfill behavior.  

---

## What's Next

**Part 23: Python Before Spark** — lazy evaluation at cluster scale.

---




# Part 23: Python Before Spark

> **After Part 22** you can run background jobs. **Async Python** (`asyncio`, FastAPI) handles thousands of concurrent **I/O-bound** requests — waiting on databases and HTTP APIs without blocking threads. Generators and lazy evaluation from Part 12 map directly to non-blocking request handling.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Generators and lazy evaluation | 12 |
| `map`, `filter`, closures | 10, 17 |
| Tuples, immutability | 4, 7 |
| Decorators (UDFs) | 10 |
| Exception handling | 13 |

**Not in this chapter:** Spark cluster administration, tuning shuffle partitions.

---

## Learning Objectives

1. Contrast **transformation** (lazy) vs **action** (eager)  
2. Map Python **generators** mental model to Spark DAG execution  
3. Explain **pickling** limits on closures sent to workers  
4. Use **`mapPartitions`** with iterator consumption per partition  
5. Prefer **built-in Spark SQL** over Python UDFs when possible  

---

## 1. Lazy Evaluation (CRITICAL)

### Mental Models

> 💡 **Initial intuition:** "Spark reads my file when I call `read`."  
> ⚠ **Wrong:** "Each line runs immediately."  
> ✅ **Correct:** "Transformations build a **plan**; **actions** (`count`, `collect`, `write`) trigger execution."

```python
# Python generator — lazy in one process
gen = (x * 2 for x in range(10**6))

# PySpark — lazy across cluster (conceptual)
# df = spark.read.csv("huge.csv")
# filtered = df.filter(df.status == "completed")
# filtered.count()   # ACTION — cluster executes plan
```

| Python | Spark |
|--------|-------|
| Generator expression | Transformation chain |
| `sum(gen)` | Action `count` / `agg` |
| One Python process | Driver + executors (JVM) |

**Handbook link:** Part 11–12 lazy evaluation.

---

## 2. Functional API: map, filter, reduce

```python
# Python
nums = [1, 2, 3, 4]
evens = list(filter(lambda x: x % 2 == 0, nums))
squares = list(map(lambda x: x**2, evens))

# RDD style (conceptual)
# rdd.filter(lambda x: x % 2 == 0).map(lambda x: x**2)
```

**Handbook link:** Part 17 functional Python.

---

## 3. Tuples and Key-Value Operations

```python
pairs = [("alice", 100), ("bob", 200), ("alice", 150)]
# reduceByKey(lambda a, b: a + b) → ("alice", 250), ("bob", 200)

for name, amount in pairs:
    process(name, amount)
```

---

## 4. Closures and Serialization

### Worked Example: What Breaks on Workers

```python
# ✅ OK — picklable closure
factor = 2
# rdd.map(lambda x: x * factor)

# ❌ FAIL — open DB connection in closure
conn = create_connection()
# rdd.map(lambda row: conn.query(row))  # conn not picklable
```

**Fix:** Open connection **inside** `mapPartitions` once per partition:

```python
def process_partition(rows):
    conn = create_connection()
    for row in rows:
        yield transform(conn, row)
    conn.close()
```

**Handbook link:** Part 10 closures; Part 12 iterators.

---

## 5. `mapPartitions` and Iterators

```python
def process_partition(iterator):
    batch = []
    for record in iterator:
        batch.append(clean(record))
        if len(batch) >= 500:
            yield batch
            batch = []
    if batch:
        yield batch
```

Same pattern as Part 9 batching — but partition-scoped on workers.

---

## 6. Schemas and Types

```python
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType

schema = StructType([
    StructField("order_id", IntegerType(), False),
    StructField("status", StringType(), True),
    StructField("unit_price", DoubleType(), True),
])
```

Map NexusMart dict keys to Spark fields explicitly — no silent type drift.

**Handbook link:** Part 4 types; Part 21 Pandas dtypes (analogous).

---

## 7. UDFs and Decorators

```python
from pyspark.sql.functions import udf
from pyspark.sql.types import StringType

@udf(returnType=StringType())
def clean_status(s):
    if s is None:
        return None
    return s.strip().lower()

# df.withColumn("status_clean", clean_status("status"))
```

| Approach | Speed |
|----------|-------|
| `F.lower(col("status"))` | Fast (JVM) |
| Python UDF | Slow (Python per row) |
| Pandas UDF (vectorized) | Middle ground |

**Handbook link:** Part 10 decorators.

---

## 8. Immutability

```python
# df2 = df.filter(...)   # df unchanged
# df3 = df2.withColumn(...) 

s = "hello"
s2 = s.upper()   # same immutability idea — Part 6
```

---

## 9. Exceptions: Driver vs Executor

| Where | Example |
|-------|---------|
| Driver | `spark.read.csv("missing")` — fails in your notebook |
| Executor | Bad row in UDF — may partial-fail; check Spark UI |

Handle row-level errors **inside** UDF or use `try_cast` in Spark SQL 3+.

---

## Bridge: NexusMart on One Machine vs Spark

| Step | Pure Python (Part 20) | PySpark |
|------|----------------------|---------|
| Read | `json` / `csv` loop | `spark.read` |
| Filter completed | list comp / generator | `df.filter` |
| Aggregate | `defaultdict` / loop | `groupBy.agg` |
| Write | `csv.writer` | `df.write.parquet` |

Master the left column first — the right is distributed syntax for the same logic.

---

## Mastery Checklist Before PySpark

- [ ] Lazy vs eager; name three **actions**  
- [ ] `map` / `filter` / lambda on RDDs or columns  
- [ ] Tuple unpacking for key-value data  
- [ ] Picklable closures; `mapPartitions` pattern  
- [ ] Iterator consumption in partition functions  
- [ ] Schema `StructType` for NexusMart-shaped data  
- [ ] UDF cost vs built-in functions  
- [ ] Immutability of DataFrames  
- [ ] Driver vs worker failures  

---

## Practice Problems

1. List five Spark **actions** and five **transformations**.  
2. Rewrite NexusMart completed-revenue aggregation as pseudocode RDD `reduceByKey`.  
3. Why is `conn = db.connect()` before `rdd.map` unsafe?  
4. When would you choose `mapPartitions` over `map`?  

---

## Interview Questions

**Beginner:** What triggers Spark to execute a job? — An action.  

**Intermediate:** Why are Python UDFs slow? — JVM↔Python per row; serialization.  

**Advanced:** Straggler task — one partition much slower; skewed keys.  

---

## Professional Notes

- Push filters **early** in the plan (predicate pushdown).  
- Avoid `collect()` on large datasets — OOM on driver.  
- Learn **Spark SQL** before RDD API for new code.  

---

## What's Next

**Part 24: Common Python Mistakes** — production bugs to eliminate before interviews.

---




# Part 24: Common Python Mistakes

> **After Part 23** you know the roadmap. This chapter collects **production bugs** — each tied to a mental model correction from earlier parts. Treat it as a pre-interview audit.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Full handbook Parts 0–23 | — |

---

## Learning Objectives

1. Recognize the **top 11** Python footguns in code review  
2. Map each bug to the **correct mental model**  
3. Fix bugs in NexusMart-style snippets  
4. Explain bugs in **interview** format (symptom → cause → fix)  

---

> **Every mistake below is a real bug that production Python code has suffered from.** Understanding these mistakes deeply will save you hours of debugging.

---

## 24.1 Mutable Default Arguments

### The Bug

```python
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("a"))    # ['a']
print(add_item("b"))    # ['a', 'b']  ← BUG! Expected ['b']
print(add_item("c"))    # ['a', 'b', 'c']
```

### Why It Happens

Default values are evaluated **once** at function definition time (when `def` executes), not each time the function is called. The same list object is shared across all calls.

### The Fix

```python
def add_item(item, items=None):
    if items is None:
        items = []        # New list created each call
    items.append(item)
    return items
```

---

## 24.2 Shallow vs Deep Copy

### The Bug

```python
original = [[1, 2], [3, 4]]
copy = original.copy()          # Shallow copy!

copy[0].append(99)
print(original)                 # [[1, 2, 99], [3, 4]] ← BUG!
```

### Why It Happens

`.copy()` creates a new outer list, but the inner lists are the **same objects**. Both lists share the same inner lists.

### The Fix

```python
import copy
deep = copy.deepcopy(original)  # Recursively copies all nested objects
```

### When to Use What

| Method | What it copies | Use when |
|---|---|---|
| `=` (assignment) | Nothing — same object | You want an alias |
| `.copy()` / `[:]` | Top-level only | Flat structures (no nesting) |
| `copy.deepcopy()` | Everything recursively | Nested structures |

---

## 24.3 `append()` Returning None

### The Bug

```python
result = [1, 2, 3].append(4)
print(result)                    # None ← BUG!

sorted_list = [3, 1, 2].sort()
print(sorted_list)               # None ← BUG!
```

### Why It Happens

In-place mutation methods (`append`, `sort`, `reverse`, `extend`, `insert`, `remove`, `clear`) return `None` by design — to signal that the operation modified the object rather than creating a new one.

### The Fix

```python
# Mutation: modify the object, ignore return value
lst = [1, 2, 3]
lst.append(4)           # Returns None, but lst is now [1, 2, 3, 4]

# Creation: use functions that return new objects
sorted_list = sorted([3, 1, 2])     # Returns new list: [1, 2, 3]
reversed_list = list(reversed([1, 2, 3]))  # Returns new list: [3, 2, 1]
```

---

## 24.4 Identity vs Equality

### The Bug

```python
a = 300
b = 300
print(a is b)           # False (usually) — they're different objects!
# But...
a = 100
b = 100
print(a is b)           # True — integer interning makes this True
```

### The Fix

```python
# ALWAYS use == for value comparison
if a == b:              # ✅ Correct
    print("Equal")

# ONLY use 'is' for None, True, False, sentinels
if result is None:      # ✅ Correct
    handle_missing()
```

---

## 24.5 Variable Aliasing

### The Bug

```python
a = [1, 2, 3]
b = a                   # b is NOT a copy — it's an alias!
b.append(4)
print(a)                # [1, 2, 3, 4] ← Surprise!
```

### The Fix

```python
b = a.copy()            # Create actual copy
b.append(4)
print(a)                # [1, 2, 3] — unaffected
```

---

## 24.6 Iterator Exhaustion

### The Bug

```python
numbers = (x**2 for x in range(5))

total = sum(numbers)    # 30 ✅
average = sum(numbers) / 5  # 0.0 ← BUG! Generator exhausted!
```

### The Fix

```python
# Option 1: Convert to list (if fits in memory)
numbers = list(x**2 for x in range(5))
total = sum(numbers)
average = sum(numbers) / len(numbers)

# Option 2: Recreate the generator
def make_squares():
    return (x**2 for x in range(5))

total = sum(make_squares())
average = sum(make_squares()) / 5
```

---

## 24.7 Scope Issues

### The Bug: `UnboundLocalError`

```python
count = 0

def increment():
    count += 1          # UnboundLocalError!
    return count
```

### Why It Happens

Python sees `count = ...` inside the function and treats `count` as **local** for the **entire** function — even before the assignment line.

### The Fix

```python
count = 0

def increment():
    global count        # Declare intent to use global
    count += 1
    return count
```

---

## 24.8 Shadowing Built-in Names

### The Bug

```python
# Overwriting built-in names
list = [1, 2, 3]           # Shadows the built-in 'list' type!
dict = {"a": 1}             # Shadows the built-in 'dict' type!
id = 42                     # Shadows the built-in 'id' function!
type = "user"               # Shadows the built-in 'type' function!

# Later...
new_list = list(range(5))   # TypeError: 'list' object is not callable
```

### The Fix

```python
# Use descriptive names instead
my_list = [1, 2, 3]
user_dict = {"a": 1}
user_id = 42
record_type = "user"
```

### Common Names to Never Shadow

`list`, `dict`, `set`, `tuple`, `str`, `int`, `float`, `bool`, `type`, `id`, `input`, `print`, `len`, `range`, `map`, `filter`, `sum`, `min`, `max`, `open`, `file`, `format`

---

## 24.9 Late Binding in Closures

### The Bug

```python
functions = []
for i in range(5):
    functions.append(lambda: i)

print([f() for f in functions])     # [4, 4, 4, 4, 4] ← All return 4!
```

### Why It Happens

The lambda captures the **variable** `i`, not its **value**. By the time the lambdas execute, the loop has finished and `i` is `4`.

### The Fix

```python
functions = []
for i in range(5):
    functions.append(lambda i=i: i)  # Capture VALUE via default arg

print([f() for f in functions])     # [0, 1, 2, 3, 4] ✅
```

---

## 24.10 String Concatenation in Loops

### The Bug (Performance)

```python
# O(n²) — creates a new string every iteration
result = ""
for word in ten_thousand_words:
    result += word + " "
```

### The Fix

```python
# O(n) — single join operation
result = " ".join(ten_thousand_words)
```

---

## 24.11 Common Data Engineering Bugs

### Bug: Not Closing Database Connections

```python
# ❌ BUG — connection leaks
conn = connect_to_db()
data = conn.query("SELECT * FROM users")
# If an exception occurs here, conn is never closed!

# ✅ FIX — context manager
with connect_to_db() as conn:
    data = conn.query("SELECT * FROM users")
# Connection always closed
```

### Bug: Loading Entire File Into Memory

```python
# ❌ BUG — OOM for large files
with open("10GB_file.csv") as f:
    data = f.read()                    # 10 GB in memory!

# ✅ FIX — process line by line
with open("10GB_file.csv") as f:
    for line in f:                     # One line at a time
        process(line)
```

### Bug: Not Handling NaN/None in Data

```python
# ❌ BUG — NaN comparisons are always False
data = [1.0, float('nan'), 3.0]
has_two = 2.0 in data                  # Fine
has_nan = float('nan') in data         # False! NaN != NaN

# ✅ FIX
import math
has_nan = any(math.isnan(x) for x in data if isinstance(x, float))
```

### Bug: Modifying Dict During Iteration

```python
# ❌ BUG — RuntimeError
d = {"a": 1, "b": 2, "c": 3}
for key in d:
    if d[key] < 2:
        del d[key]                     # RuntimeError: dictionary changed size

# ✅ FIX — iterate over a copy of keys
for key in list(d.keys()):
    if d[key] < 2:
        del d[key]

# ✅ FIX — dict comprehension
d = {k: v for k, v in d.items() if v >= 2}
```

---

## Quick Reference: Bugs and Fixes

| Bug | Fix |
|---|---|
| Mutable default args | Use `None` sentinel |
| Shallow copy of nested data | Use `copy.deepcopy()` |
| `append()` returning None | Don't assign the result |
| `is` instead of `==` | Use `==` for values; `is` only for None |
| Variable aliasing | Use `.copy()` or `deepcopy()` |
| Iterator exhaustion | Convert to list or recreate generator |
| `UnboundLocalError` | Use `global` or `nonlocal` keyword |
| Shadowing builtins | Use descriptive names |
| Late binding closures | Capture with default arg `i=i` |
| String concat in loops | Use `"".join()` |

---

## Practice Problems

1. Spot the bug: `backup = original` then mutate `backup`.  
2. Fix closure: `[lambda: i for i in range(3)]` printing all 3s.  
3. Explain iterator exhaustion with `gen = (x for x in data)` used twice.  
4. Code review: `if user_id is 1000:` — what's wrong?  

---

## Interview Questions

**Beginner:** Mutable default argument — cause and fix?  

**Intermediate:** Shallow copy nested list — demonstrate with diagram.  

**Advanced:** Why `except Exception: pass` fails audits.  

---

## What's Next

**Part 25: Final Master Revision** — cheat sheets, interview bank, 30-day plan.

---




# Part 25: Final Master Revision

> **You completed Parts 0–24.** Use this chapter for **spaced revision**, interview drills, and the **30-day plan** — not for first-time learning.

> **Still on Parts 7–24?** Use **START_HERE.md** first — come back here when you finish Part 20.

---

## Prerequisites

| You should already know | Part |
|-------------------------|------|
| Entire handbook | 0–24 |
| NexusMart capstone | 20 |

---

## How to Use This Part

1. **Week 1–2:** Cheat sheets below — close the book, recite from memory.  
2. **Week 3:** Interview questions — answer aloud with examples.  
3. **Week 4:** 30-day plan tail + redo Part 20 capstone timed (90 min).  

---

## 25.1 Complete Python Cheat Sheet

### Data Types

| Type | Mutable | Ordered | Hashable | Example |
|---|---|---|---|---|
| `int` | ❌ | N/A | ✅ | `42` |
| `float` | ❌ | N/A | ✅ | `3.14` |
| `bool` | ❌ | N/A | ✅ | `True` |
| `str` | ❌ | ✅ | ✅ | `"hello"` |
| `bytes` | ❌ | ✅ | ✅ | `b"hello"` |
| `tuple` | ❌ | ✅ | ✅* | `(1, 2, 3)` |
| `frozenset` | ❌ | ❌ | ✅ | `frozenset({1,2})` |
| `NoneType` | ❌ | N/A | ✅ | `None` |
| `list` | ✅ | ✅ | ❌ | `[1, 2, 3]` |
| `set` | ✅ | ❌ | ❌ | `{1, 2, 3}` |
| `dict` | ✅ | ✅ (3.7+) | ❌ | `{"a": 1}` |
| `bytearray` | ✅ | ✅ | ❌ | `bytearray(b"hi")` |

*Tuples are hashable only if all elements are hashable.

### Falsy Values

`False`, `0`, `0.0`, `0j`, `""`, `b""`, `[]`, `()`, `{}`, `set()`, `range(0)`, `None`

---

## 25.2 Memory Model Summary

### Core Rules

1. **Variables are labels**, not boxes — they reference objects
2. **Assignment never copies** — it creates a new reference to the same object
3. **Objects have identity, type, and value** — accessed via `id()`, `type()`, direct access
4. **`is` checks identity** (same object); **`==` checks equality** (same value)
5. **Mutable objects can be changed in-place**; immutable objects cannot
6. **Reference counting** is the primary GC mechanism; generational GC handles cycles
7. **Integer interning** caches -5 to 256; **string interning** caches identifier-like strings

---

## 25.3 Data Structure Complexity Summary

### List

| Operation | Complexity |
|---|---|
| Index `lst[i]` | O(1) |
| Append `lst.append(x)` | O(1)* |
| Insert at 0 `lst.insert(0, x)` | O(n) |
| Pop from end `lst.pop()` | O(1) |
| Pop from start `lst.pop(0)` | O(n) |
| Search `x in lst` | O(n) |
| Sort `lst.sort()` | O(n log n) |
| Slice `lst[i:j]` | O(j-i) |

### Dict / Set

| Operation | Average |
|---|---|
| Lookup / `in` | O(1) |
| Insert | O(1) |
| Delete | O(1) |
| Iteration | O(n) |

### String

| Operation | Complexity |
|---|---|
| Index `s[i]` | O(1) |
| Concatenation `s + t` | O(len(s) + len(t)) |
| Join `"".join(lst)` | O(total length) |
| Search `sub in s` | O(n) |

---

## 25.4 Python Interview Questions

### Fundamentals

| # | Question | Key Points |
|---|---|---|
| 1 | Is Python compiled or interpreted? | Both — source → bytecode → PVM |
| 2 | What is the GIL? | Mutex limiting one thread for bytecode execution |
| 3 | What is dynamic typing? | Types belong to objects, not variables |
| 4 | What is duck typing? | Behavior matters, not type — "if it quacks..." |
| 5 | What are mutable vs immutable types? | Mutable: list, dict, set; Immutable: int, str, tuple |

### Data Model

| # | Question | Key Points |
|---|---|---|
| 6 | How do variables work in Python? | Labels referencing objects (not boxes holding values) |
| 7 | `is` vs `==`? | `is` = same object; `==` = same value |
| 8 | What is integer interning? | CPython caches -5 to 256 |
| 9 | How does garbage collection work? | Reference counting + generational GC |
| 10 | What happens with `a = b` when b is a list? | Aliasing — both point to same object |

### Data Structures

| # | Question | Key Points |
|---|---|---|
| 11 | How are dicts implemented? | Hash table with open addressing |
| 12 | How are lists implemented? | Dynamic array of pointers |
| 13 | Why are sets O(1) for lookup? | Hash table — compute hash, find slot |
| 14 | What makes something hashable? | Immutable + has `__hash__` + has `__eq__` |
| 15 | When to use list vs tuple vs set vs dict? | Based on mutability, ordering, lookup speed needs |

### Functions

| # | Question | Key Points |
|---|---|---|
| 16 | What is LEGB? | Local → Enclosing → Global → Built-in scope |
| 17 | What is a closure? | Function capturing enclosing scope variables |
| 18 | How do decorators work? | `@dec` = `func = dec(func)` — function wrapping |
| 19 | What is the mutable default argument bug? | Defaults created once; use None sentinel |
| 20 | `*args` vs `**kwargs`? | `*args` = tuple of positional; `**kwargs` = dict of keyword |

### Iteration

| # | Question | Key Points |
|---|---|---|
| 21 | Iterable vs Iterator? | Iterable has `__iter__`; Iterator has `__next__` |
| 22 | What is a generator? | Function with `yield`; lazy iterator; O(1) memory |
| 23 | Can generators be reused? | No — exhausted after one pass |
| 24 | List comprehension vs generator expression? | `[...]` = list in memory; `(...)` = lazy iterator |
| 25 | What is lazy evaluation? | Compute on demand; essential for large data |

### Advanced

| # | Question | Key Points |
|---|---|---|
| 26 | Shallow vs deep copy? | Shallow copies top-level; deep copies everything |
| 27 | What is `__slots__`? | Restricts attributes, saves memory (no `__dict__`) |
| 28 | What is a context manager? | `__enter__` / `__exit__` for resource management |
| 29 | Threading vs multiprocessing? | Threading for I/O-bound; multiprocessing for CPU-bound |
| 30 | What is `@dataclass`? | Auto-generates `__init__`, `__repr__`, `__eq__` |

---

## 25.5 Python for Data Engineers Roadmap

### Phase 1: Python Foundation (Weeks 1-3)

| Week | Focus | Parts |
|---|---|---|
| 1 | Python internals, variables, data types | Parts 1-4 |
| 2 | Operators, strings, collections | Parts 5-7 |
| 3 | Control flow, loops, functions | Parts 8-10 |

### Phase 2: Intermediate Python (Weeks 4-5)

| Week | Focus | Parts |
|---|---|---|
| 4 | Comprehensions, iterators, generators | Parts 11-12 |
| 5 | Exception handling, file I/O, modules | Parts 13-15 |

### Phase 3: Advanced Python (Weeks 6-7)

| Week | Focus | Parts |
|---|---|---|
| 6 | OOP, functional programming | Parts 16-17 |
| 7 | Memory, performance, advanced modules | Parts 18-19 |

### Phase 4: Data Engineering Python (Weeks 8-9)

| Week | Focus | Parts |
|---|---|---|
| 8 | DE patterns, ETL, production code | Part 20 |
| 9 | Pre-Pandas, pre-Airflow, pre-Spark | Parts 21-23 |

### Phase 5: Mastery (Week 10)

| Week | Focus | Parts |
|---|---|---|
| 10 | Common mistakes, revision, practice | Parts 24-25 |

---

## 25.6 30-Day Revision Plan

| Day | Topic | Action |
|---|---|---|
| 1 | Python internals | Re-read Part 2, trace bytecode with `dis` |
| 2 | Variables & references | Draw memory diagrams for 5 code snippets |
| 3 | Data types | Write type conversion examples for all types |
| 4 | Operators | Practice short-circuit evaluation and bitwise |
| 5 | Strings | Solve 5 string cleaning challenges |
| 6 | Lists | Implement a dynamic array from scratch |
| 7 | Dicts & Sets | Build a word frequency counter using Counter |
| 8 | Control flow | Refactor 3 functions from nested to guard clauses |
| 9 | Loops | Use enumerate, zip, range in real data processing |
| 10 | Functions | Write 5 decorators (timer, logger, retry, cache, validate) |
| 11 | Scope | Trace LEGB resolution for 5 code examples |
| 12 | Comprehensions | Convert 10 loops to comprehensions (and back) |
| 13 | Iterators | Build a custom iterator class |
| 14 | Generators | Build a streaming CSV pipeline with generators |
| 15 | Exception handling | Implement retry with exponential backoff |
| 16 | File I/O | Process a 100MB CSV with constant memory |
| 17 | Modules | Create a proper package with `__init__.py` |
| 18 | OOP basics | Build an ETL framework with base classes |
| 19 | OOP advanced | Implement 5 dunder methods on a custom class |
| 20 | Functional | Build a pipeline using `map`, `filter`, `reduce` |
| 21 | Performance | Profile code, optimize with proper data structures |
| 22 | Advanced modules | Practice itertools, collections, functools |
| 23 | DE patterns | Build a complete CSV-to-JSON ETL pipeline |
| 24 | Data validation | Build a schema validator |
| 25 | Pre-Pandas review | Verify all prerequisites |
| 26 | Pre-Airflow review | Write a mock DAG structure |
| 27 | Pre-Spark review | Practice lazy evaluation and closures |
| 28 | Common mistakes | Code each bug and its fix from Part 24 |
| 29 | Interview prep | Answer all 30 interview questions from memory |
| 30 | Final test | Build a production ETL pipeline from scratch |

---

## 25.7 Practical Mini Projects

### Project 1: Log File Analyzer

Build a tool that processes Apache/Nginx log files to extract metrics:
- Parse log format with regex
- Count requests per endpoint
- Calculate average response time
- Find error patterns
- Use generators for memory efficiency

### Project 2: JSON Data Pipeline

Build an ETL pipeline that:
- Reads NDJSON from an API endpoint
- Flattens nested structures
- Validates against a schema
- Cleans and transforms data
- Writes to CSV/Parquet format
- Includes logging and error handling

### Project 3: Data Quality Framework

Build a reusable framework that:
- Validates schema (required fields, types)
- Checks data quality (nulls, ranges, patterns)
- Generates quality reports
- Supports configurable rules
- Uses OOP with base/derived validators

### Project 4: File Watcher Pipeline

Build a pipeline that:
- Watches a directory for new files
- Processes new files based on format (CSV, JSON, Parquet)
- Routes to appropriate transformers
- Handles errors with retry
- Logs all activity

### Project 5: Mini Workflow Orchestrator

Build a simplified Airflow-like system that:
- Defines tasks as Python functions
- Supports task dependencies (DAG)
- Executes tasks in correct order
- Handles retries on failure
- Produces execution reports

---

## 25.8 Recommended Next Steps

### After Python Mastery

| Priority | Tool/Framework | Why |
|---|---|---|
| **1** | SQL | The #1 skill for data engineers |
| **2** | Pandas | Python data manipulation |
| **3** | Apache Airflow | Workflow orchestration |
| **4** | Apache Spark (PySpark) | Distributed data processing |
| **5** | Docker | Containerization |
| **6** | dbt | Analytics engineering |
| **7** | Cloud Platform (AWS/GCP/Azure) | Production deployment |
| **8** | Kafka / Event Streaming | Real-time data |
| **9** | Terraform | Infrastructure as code |
| **10** | System Design | Designing data systems |

### Resources

| Resource | Type | Focus |
|---|---|---|
| Fluent Python (Luciano Ramalho) | Book | Deep Python mastery |
| Python Cookbook (David Beazley) | Book | Practical recipes |
| CPython Internals (Anthony Shaw) | Book | Implementation details |
| Real Python | Website | Tutorials and articles |
| Python Documentation | Website | Official reference |
| LeetCode / HackerRank | Practice | Algorithm challenges |
| Designing Data-Intensive Applications | Book | System design for data |

---

## Final Words

Python mastery is not about memorizing syntax — it's about building **mental models** that let you predict Python's behavior in any situation. If you understand:

1. **Variables are labels, not boxes**
2. **Everything is an object with identity, type, and value**
3. **Assignment creates references, not copies**
4. **Mutable vs immutable determines in-place modification**
5. **Generators enable O(1) memory processing**
6. **The iterator protocol powers all iteration**
7. **Functions are first-class objects**
8. **LEGB governs name resolution**

...then you have a **rock-solid foundation** for Data Engineering, Data Science, and any Python-based career path.

---

*This handbook is designed for revision. Return to any chapter whenever you need to refresh a concept. The checklist at the end of each chapter tells you if you've truly mastered the material.*

---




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




# Practice Solutions — Python Mastery Handbook

> Attempt every problem **without** this file first. Solutions are reference implementations.

**Setup:** Run from the handbook directory so `from nexusmart import ...` works.

---

## Part 1

```python
# 3. Pythonic loop
items = [1, 2, 3]
doubled = [x * 2 for x in items if x > 0]
```

---

## Part 2

```python
import dis
f = lambda x: x * 2
dis.dis(f)
# EAFP
try:
    data = obj.read()
except AttributeError:
    raise TypeError("file-like object required")
```

---

## Part 4

```python
import math
from decimal import Decimal
print(0.1 + 0.2)
print(math.isclose(0.1 + 0.2, 0.3))
print(Decimal("0.1") + Decimal("0.2"))
```

---

## Part 5

```python
print(-7 // 2, -7 % 2)   # -4, 1
print(0 or "" or "hello")  # hello
print(1 or 2 or 3)         # 1
```

---

## Part 6

```python
import re
s = "NexusMart 🐍"
b = s.encode("utf-8")
print(len(s), len(b))
pat = re.compile(r"(?P<level>\w+) (?P<date>\d{4}-\d{2}-\d{2})")
```

---

## Part 0

```python
import sys
print(sys.version)

from nexusmart import CUSTOMERS
for c in CUSTOMERS:
    print(c["name"])

CUSTOMERS[0]["email"] = "alice.new@example.com"
```

---

## Part 7 — Collections

```python
from collections import defaultdict, namedtuple, Counter
import copy
from nexusmart import CUSTOMERS, ORDERS, PRODUCTS

# 1
by_cust = defaultdict(list)
for o in ORDERS:
    by_cust[o["customer_id"]].append(o)

# 2
alice_products = {o["product_id"] for o in ORDERS if o["customer_id"] == 1}

# 3
all_ids = {c["id"] for c in CUSTOMERS}
with_orders = {o["customer_id"] for o in ORDERS}
no_orders = all_ids - with_orders  # {4, 5}

# 4
original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)
deep[0].append(99)
assert original == [[1, 2], [3, 4]]

# 6
OrderLine = namedtuple("OrderLine", ["order_id", "customer_id", "qty", "unit_price", "status"])
lines = [OrderLine(o["order_id"], o["customer_id"], o["qty"], o["unit_price"], o["status"]) for o in ORDERS]
total = sum(ln.qty * ln.unit_price for ln in lines if ln.status == "completed")
```

---

## Part 8 — Control Flow

```python
def is_valid_email(s):
    return bool(s) and isinstance(s, str) and "@" in s and "." in s.split("@")[-1]

def classify_severity(event: dict) -> str:
    match event:
        case {"severity": "error", "code": int(c)}:
            return f"ERROR:{c}"
        case {"severity": "warning", "code": int(c)}:
            return f"WARN:{c}"
        case _:
            return "UNKNOWN"

threshold = config.get("min") if config.get("min") is not None else 100
```

---

## Part 9 — Loops

```python
from itertools import islice
from nexusmart import ORDERS, CUSTOMERS

for o in ORDERS:
    if o["customer_id"] == 1:
        print(o["order_id"])

for i, o in enumerate(ORDERS, start=1):
    print(i, o["order_id"])

def batched(it, n):
    it = iter(it)
    while batch := list(islice(it, n)):
        yield batch

# Fix mutate-while-iterate
items = [1, 2, 3, 4, 5]
items = [x for x in items if x % 2 != 0]
```

---

## Part 10 — Functions

```python
import time
import functools

def normalize_email(record):
    e = record.get("email")
    return e.strip().lower() if e else None

def append_to(item, target=None):
    if target is None:
        target = []
    target.append(item)
    return target

def log_duration(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        out = func(*args, **kwargs)
        print(f"{func.__name__}: {time.perf_counter() - t0:.3f}s")
        return out
    return wrapper

# Late binding fix
fns = [lambda i=i: i for i in range(3)]

def merge_configs(default, **overrides):
    out = default.copy()
    out.update(overrides)
    return out
```

---

## Part 11 — Comprehensions

```python
from nexusmart import CUSTOMERS, PRODUCTS, ORDERS

us_emails = [c["email"] for c in CUSTOMERS if c["country"] == "US"]
product_names = {p["id"]: p["name"] for p in PRODUCTS}
categories = {p["category"] for p in PRODUCTS}
high_price_count = sum(1 for o in ORDERS if o["unit_price"] > 100)
```

---

## Part 12 — Iterators & Generators

```python
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.strip()

class Countdown:
    def __init__(self, n):
        self.n = n
    def __iter__(self):
        return self
    def __next__(self):
        if self.n <= 0:
            raise StopIteration
        self.n -= 1
        return self.n + 1

def completed_totals(orders):
    for o in orders:
        if o["status"] == "completed":
            yield o["qty"] * o["unit_price"]

# list(gen); list(gen) — second is empty because generator exhausted
```

---

## Part 13 — Exceptions

```python
class PipelineError(Exception):
    pass
class ExtractError(PipelineError):
    pass
class TransformError(PipelineError):
    pass

def clean_with_errors(rows):
    good, bad = [], []
    for i, row in enumerate(rows, 1):
        try:
            good.append(clean_csv_record(row))
        except ValueError as e:
            bad.append({"line": i, "error": str(e), "row": row})
    return good, bad
```

---

## Part 14 — Files

```python
import csv, json
from nexusmart import ORDERS

with open("orders.json", "w", encoding="utf-8") as f:
    json.dump(ORDERS, f, indent=2, ensure_ascii=False)

completed = [o for o in ORDERS if o["status"] == "completed"]
with open("completed.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=completed[0].keys())
    w.writeheader()
    w.writerows(completed)

# NDJSON stream read
def read_ndjson(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)
```

---

## Part 15–16 — Modules & OOP (sketches)

```python
# dataclass OrderLine — see Part 16
from dataclasses import dataclass

@dataclass
class OrderLine:
    order_id: int
    qty: int
    unit_price: float
    @property
    def total(self):
        return self.qty * self.unit_price
```

---

## Part 17 — Functional

```python
from functools import reduce
from nexusmart import ORDERS

expensive = list(filter(lambda o: o["unit_price"] > 100, ORDERS))
max_line = reduce(
    lambda a, b: max(a, b),
    (o["qty"] * o["unit_price"] for o in ORDERS),
    0.0,
)
```

---

## Part 18 — Performance

- `sys.getsizeof(list(range(10**6)))` ≫ `sys.getsizeof(range(10**6))`  
- `in list` → O(n); `in set` → O(1) average  
- Nested `ORDERS × CUSTOMERS` → O(n × m)  

---

## Part 19 — Advanced

```python
from pathlib import Path
from datetime import datetime, timezone
from nexusmart import ORDERS

list(Path(".").glob("*.csv"))
datetime.fromisoformat("2026-01-15T08:30:00+00:00")

def revenue(orders: list[dict]) -> float:
    return sum(o["qty"] * o["unit_price"] for o in orders if o["status"] == "completed")
```

---

## Part 20 — Capstone Project 1

See full script in repository history or build from Part 20 §20.1 pattern:

- `customers_by_id` dict lookup  
- Filter `status == "completed"`  
- Write `reports/revenue_by_customer.csv` + `reports/summary.json`  
- `logging.info` per stage  

**Expected total revenue (completed):** `$1,809.96`

---

## Part 21 — Before Pandas

```python
from nexusmart import ORDERS
lines = [
    {"order_id": o["order_id"], "line_total": o["qty"] * o["unit_price"]}
    for o in ORDERS
    if o["status"] == "completed"
]
mask = [o["status"] == "completed" for o in ORDERS]
filtered = [o for o, m in zip(ORDERS, mask) if m]
```

---

## Part 22–23 — Conceptual Answers

**Airflow:** Parse-time vs run-time; pass `python_callable=fn` not `fn()`; idempotent `output/dt={ds}/`.

**Spark transformations:** `map`, `filter`, `select`, `join`, `groupBy`  
**Actions:** `count`, `collect`, `show`, `write`, `take`

**`conn` before `rdd.map`:** connection not picklable — open inside `mapPartitions`.

---

## Part 24 — Bugs

1. `backup = original` → shared reference; use `.copy()` or `deepcopy`.  
2. `[lambda: i for i in range(3)]` → all return 2; use `lambda i=i: i`.  
3. Second `list(gen)` empty — generators one-shot.  
4. `user_id is 1000` → use `==`; `is` only for `None` and sentinels.

---

*End of solutions index. Extend as you add custom exercises.*




<div style="page-break-before:always; text-align:center; padding-top:80px;">
<h1 style="font-size:28px; color:#1e40af; border-bottom:2.5px solid #3b82f6; display:inline-block; padding-bottom:6px; page-break-before:auto;">About the Author</h1>
<div style="max-width:400px; margin:36px auto; padding:32px 40px; border:1px solid #e2e8f0; border-radius:12px; background:#f8fafc; text-align:center;">
<p style="font-size:12px; color:#64748b; margin-bottom:4px;">Created by</p>
<h2 style="font-size:26px; color:#0f172a; border:none; margin:8px 0 12px 0;">Srujan Prabhu</h2>
<p style="font-size:13px; font-weight:600; color:#334155;">B.Tech Computer Science (Data Science)</p>
<p style="font-size:12px; color:#475569; margin-top:16px; margin-bottom:4px;">Currently focusing on</p>
<p style="font-size:13px; font-weight:600; color:#1e3a5f; line-height:1.8;">Java Backend Engineering<br/>Data Structures & Algorithms<br/>Spring Boot<br/>Backend System Design</p>
<hr style="border:none; border-top:1px solid #e2e8f0; margin:20px 0;"/>
<p style="font-size:11px; color:#2563eb;"><a href="https://www.linkedin.com/in/srujan-prabhu-itukulapati-104511324" style="color:#2563eb;">linkedin.com/in/srujan-prabhu-itukulapati-104511324</a></p>
</div>
<p style="font-size:12px; color:#94a3b8; font-style:italic; margin-top:30px;">Built for the learner who wants to understand Python — not memorize syntax.</p>
</div>
