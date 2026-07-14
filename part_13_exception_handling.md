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

*Previous: [Part 12 — Iterables, Iterators, and Generators](part_12_iterables_iterators_generators.md) | Next: [Part 14 — File Handling](part_14_file_handling.md)*
