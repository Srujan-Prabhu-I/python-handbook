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

*Previous: [Part 21 — Python Before Pandas](part_21_python_before_pandas.md) | Next: [Part 23 — Python Before Spark](part_23_python_before_spark.md)*
