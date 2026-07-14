# Part 1: Introduction to Python

> **After [Part 0](part_00_before_python.md)** you have Python installed and NexusMart data ready. Here you learn **what Python is**, why it dominates data work, and how the ecosystem fits together.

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

*Previous: [Part 0 — Before Python](part_00_before_python.md) | Next: [Part 2 — How Python Works Internally](part_02_how_python_works.md)*
