# Python Handbook

Python from zero, with a data engineering focus. 26 parts, for Python 3.12 and later.

**Version:** 2.0 (final) · **June 2026**  
**26 parts (0–25)** · **~12,000 lines** · **Python 3.12+**

Your **single path from zero programming knowledge** to **strong intermediate Python** with **data engineering** depth — same philosophy as the SQL Mastery Handbook, optimized for future API and service developers.

### Ready to study?

| You are… | Open this |
|----------|-----------|
| **Starting from zero** | [Part 0](part_00_before_python.md) → Part 1 |
| **Finished Parts 1–6** | **[START_HERE.md](START_HERE.md)** → [Part 7](part_07_collections_data_structures.md) |
| **Reviewing for interviews** | [Part 25](part_25_final_master_revision.md) + [Part 24](part_24_common_mistakes.md) |

---

## What You Will Gain

After reading all parts **in order** and **practicing** (especially Part 20 on NexusMart):

| Skill area | Outcome |
|------------|---------|
| **Python core** | Correct mental model for variables, types, operators, strings, collections |
| **Control & functions** | Loops, comprehensions, scope, closures, decorators, iterators, generators |
| **Professional Python** | Exceptions, files, modules, OOP, typing, pathlib, datetime |
| **Performance** | Big-O for builtins, memory model, when to use deque/set/dict |
| **Data engineering** | Request handling, validation, service layers, caching, background jobs, API patterns |
| **Next tools** | Ready for FastAPI/Django, PostgreSQL, Redis, and async services (Parts 21–23 bridge chapters) |
| **Interviews** | Strong junior / intern level for data engineering Python roles |

**Not the primary goal of this volume:** Building a full production FastAPI/Django app end-to-end, deep async frameworks, CPython contributor-level internals, or ML theory. This handbook builds the **Python mastery** those frameworks assume.

---

## Who This Is For

- Beginners with **no prior programming experience**
- Career switchers targeting **data engineering**, **API development**, or **full-stack** roles (Python side)
- Developers who know some Python but want **internals depth** and **production service thinking**
- Readers of the **SQL Mastery Handbook** who want the same teaching style for Python

**Prerequisites:** Basic computer literacy (files, terminal). Optional: SQL helps for Parts 20–23.

---

## How to Study

1. Read parts **in numeric order** (0 → 25).  
2. **Do not skip Part 3** before heavy use of lists and dicts (reference model).  
3. Copy **NexusMart** data once from [Part 0](part_00_before_python.md).  
4. **Run every code example** in a REPL or script; complete each part's **Practice Problems**.  
5. Build the **Part 20** data engineering capstone before starting FastAPI (see Part 21).  
6. Use **Part 25** for cheat sheets, interview drills, and the 30-day plan.

**Estimated time (deep read + practice):** 12–16 weeks at ~15–20 hours/week for the full path; 8–10 weeks for the DE minimum path below.

---

## NexusMart — One Dataset for All Examples

All chapters from Part 7 onward use the same fictional store, **NexusMart**:

**Entities:** `CUSTOMERS` · `PRODUCTS` · `ORDERS` (Python lists of dicts)

| Canonical fact | Value |
|----------------|--------|
| Customers with **no orders** | David (4), Eve (5) |
| Carol | Has **order 4** only |
| Alice | Orders 1, 2, 5 |
| Cancelled order | order_id **5** |
| Line total | `qty * unit_price` |

- **Data & setup:** [Part 0](part_00_before_python.md)  
- **Collections & joins in pure Python:** [Part 7](part_07_collections_data_structures.md)  
- **Capstone pipeline:** [Part 20](part_20_data_engineering_python.md)

---

## Table of Contents

### Part 0 — Before Python

| # | Chapter | Description |
|---|---------|-------------|
| 0 | [Before Python](part_00_before_python.md) | Install Python, study method, NexusMart dataset |

### Part 1 — Foundation (1–6)

*Same structure as SQL handbook / Part 7+: prerequisites, learning objectives, worked examples, practice problems, interview Qs, professional notes, what's next.*

| # | Chapter | Description |
|---|---------|-------------|
| 1 | [Introduction to Python](part_01_introduction.md) | History, ecosystem, Zen of Python, data engineering landscape |
| 2 | [How Python Works Internally](part_02_how_python_works.md) | CPython, bytecode, PVM, typing axes, GIL |
| 3 | [Variables, Objects, and References](part_03_variables_objects_references.md) | Names vs objects, `is`/`==`, GC, interning |
| 4 | [Python Data Types](part_04_data_types.md) | int, float, str, bool, bytes, None — internals |
| 5 | [Operators](part_05_operators.md) | Arithmetic, logical, bitwise, walrus, precedence |
| 6 | [Strings Deep Dive](part_06_strings_deep_dive.md) | Unicode, UTF-8, f-strings, regex, API/log text |

### Part 2 — Core Language (7–12)

| # | Chapter | Description |
|---|---------|-------------|
| 7 | [Collections and Data Structures](part_07_collections_data_structures.md) | list, tuple, set, dict — internals, complexity |
| 8 | [Control Flow](part_08_control_flow.md) | Conditionals, truthiness, match-case, guard clauses |
| 9 | [Loops and Iteration](part_09_loops_iteration.md) | for, while, enumerate, zip, range, batching |
| 10 | [Functions](part_10_functions.md) | Scope, LEGB, closures, decorators, *args/**kwargs |
| 11 | [Comprehensions](part_11_comprehensions.md) | List/set/dict comprehensions, generator expressions |
| 12 | [Iterables, Iterators, and Generators](part_12_iterables_iterators_generators.md) | Protocol, yield, lazy pipelines |

### Part 3 — Professional Python (13–16)

| # | Chapter | Description |
|---|---------|-------------|
| 13 | [Exception Handling](part_13_exception_handling.md) | try/except, custom exceptions, production patterns |
| 14 | [File Handling](part_14_file_handling.md) | CSV, JSON, NDJSON, large files, context managers |
| 15 | [Modules and Packages](part_15_modules_packages.md) | Imports, venv, pip, pyproject.toml |
| 16 | [Object-Oriented Programming](part_16_oop.md) | Classes, inheritance, dataclasses, dunder methods |

### Part 4 — Advanced & Performance (17–19)

| # | Chapter | Description |
|---|---------|-------------|
| 17 | [Functional Python](part_17_functional_python.md) | map, filter, reduce, pipelines |
| 18 | [Python Memory and Performance](part_18_memory_performance.md) | Stack/heap, Big-O tables, optimization |
| 19 | [Advanced Python](part_19_advanced_python.md) | itertools, collections, pathlib, datetime, typing, concurrency intro |

### Part 5 — Data Engineering Capstone & Bridges (20–23)

| # | Chapter | Description |
|---|---------|-------------|
| 20 | [Data Engineering Python](part_20_data_engineering_python.md) | *Being adapted* → data engineering service capstone (validation, logging, NexusMart API projects) |
| 21 | [Python Before Pandas](part_21_python_before_pandas.md) | *Being adapted* → Python Before FastAPI / web frameworks |
| 22 | [Python Before Airflow](part_22_python_before_airflow.md) | *Being adapted* → Python Before Background Jobs (queues, cron, workers) |
| 23 | [Python Before Spark](part_23_python_before_spark.md) | *Being adapted* → Python Before Async & Concurrent Services |

### Part 6 — Mastery (24–25)

| # | Chapter | Description |
|---|---------|-------------|
| 24 | [Common Python Mistakes](part_24_common_mistakes.md) | Production bugs with fixes |
| 25 | [Final Master Revision](part_25_final_master_revision.md) | Cheat sheets, interviews, 30-day plan |

---

## Topics Covered (Complete Map)

### Language fundamentals
- Why Python; execution model (source → bytecode → PVM)  
- Variables as names; identity vs equality; reference counting + generational GC  
- Built-in types; mutability; truthiness; float vs `Decimal`  
- Operators; short-circuit; membership complexity  

### Strings & text
- Unicode vs UTF-8; encode/decode; immutability; `join` vs `+=`  
- f-strings; regex for logs and CSV cleanup  

### Collections & algorithms
- Dynamic arrays; hash tables; shallow vs deep copy  
- `defaultdict`, `Counter`, `deque`; set algebra for data quality  
- Control flow; `match-case`; guard clauses  
- Iterator protocol; generators for streaming responses and large payloads  

### Professional skills
- Exceptions; context managers; CSV/JSON/NDJSON  
- Modules; virtual environments; dependency files  
- OOP; dataclasses; composition over inheritance  

### Performance & advanced stdlib
- Big-O reference; profiling mindset  
- `itertools`, `functools`, `pathlib`, `datetime`, type hints  
- Threading vs multiprocessing vs GIL (conceptual)  

### Data engineering
- Request validation, service layers, and error handling in pure Python  
- Logging, batching, idempotency on NexusMart data engineering domain  
- Bridges to FastAPI, background jobs, async I/O  

### Mastery
- 11+ anti-patterns with fixes  
- Interview question bank; 30-day revision schedule  

---

## Diagrams

Professional diagrams live in [`diagrams/`](diagrams/):

| Diagram | Used In |
|---------|---------|
| Python Execution Model | Part 2 |
| Memory Reference Model | Part 3 |
| List Dynamic Array | Part 7 |
| Dictionary Hash Table | Part 7 |
| Iterator Protocol | Part 12 |
| Generator Lifecycle | Part 12 |
| LEGB Scope Rule | Part 10 |
| Stack vs Heap Memory | Part 18 |
| Decorator Flow | Part 10 |
| Service / API Layer Architecture | Part 20 |
| Garbage Collection | Parts 3, 18 |
| Shallow vs Deep Copy | Parts 7, 24 |

---

## Key Mental Model Corrections

| Concept | Wrong | Correct | Part |
|---------|-------|---------|------|
| Variables | Boxes holding values | Labels pointing to objects | 3 |
| `is` vs `==` | Interchangeable | `is` = same object; `==` = same value | 3 |
| Mutability | Can't change the variable | Can't change the **object** (for immutables) | 4 |
| Assignment | Copies the value | Creates another reference | 3 |
| `.copy()` | Full independent copy | Shallow — nested objects shared | 7, 24 |
| `append()` | Returns new list | Returns `None`; mutates in place | 7 |
| LEGB | Can assign globals freely | Assignment makes name local | 10 |
| Iterable vs iterator | Same thing | Iterable = can iterate; iterator = single-use | 12 |
| Generators | Functions that return lists | Resumable, lazy value producers | 12 |
| Dynamic typing | Weak typing | Dynamic **and** strong (no silent coercion) | 2 |

---

## Data Engineering Minimum Path (8–10 weeks)

| Week | Parts | Focus |
|------|-------|-------|
| 1–2 | 0–3 | Install, execution model, references |
| 3–4 | 4–6 | Types, operators, strings |
| 5–6 | 7–9 | Collections, control flow, loops |
| 7–8 | 10–12 | Functions, decorators, generators |
| 9–10 | 13–14, 20–21 | Files, exceptions, data engineering capstone, FastAPI readiness |

---

## Practice Solutions

Worked answers for chapter exercises: **[PRACTICE_SOLUTIONS.md](PRACTICE_SOLUTIONS.md)** (try problems first).

---

## Repository Files

| File | Purpose |
|------|---------|
| `part_00_before_python.md` … `part_25_final_master_revision.md` | All chapters |
| [nexusmart.py](nexusmart.py) | Canonical practice data |
| [START_HERE.md](START_HERE.md) | Week-by-week plan from Part 7 |

| [PRACTICE_SOLUTIONS.md](PRACTICE_SOLUTIONS.md) | Exercise answers |
| [diagrams/](diagrams/) | 12 reference diagrams |

---

## Statistics

- **26 chapters** (Part 0 + Parts 1–25)  
- **~12,000 lines** of content  
- **12 professional diagrams**  
- **30+ interview questions** with graded difficulty  
- **Practice problems** in every part from Part 0 onward  
- **NexusMart** dataset + 3 graded capstone projects (Part 20)  
- **30-day revision plan** in Part 25  

---

*Built for the learner who wants to **understand** Python — not memorize syntax.*
