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

*Previous: [Part 20 — Data Engineering Python](part_20_data_engineering_python.md) | Next: [Part 22 — Python Before Airflow](part_22_python_before_airflow.md)*
