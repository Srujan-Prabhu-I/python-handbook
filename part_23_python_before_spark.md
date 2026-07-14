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

*Previous: [Part 22 — Python Before Airflow](part_22_python_before_airflow.md) | Next: [Part 24 — Common Python Mistakes](part_24_common_mistakes.md)*
