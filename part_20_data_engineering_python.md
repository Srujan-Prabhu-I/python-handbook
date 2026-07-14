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

Solutions and hints: [PRACTICE_SOLUTIONS.md](PRACTICE_SOLUTIONS.md).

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

*Previous: [Part 19 — Advanced Python](part_19_advanced_python.md) | Next: [Part 21 — Python Before FastAPI](part_21_python_before_pandas.md)*
