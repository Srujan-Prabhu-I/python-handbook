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

*Previous: [Part 15 — Modules and Packages](part_15_modules_packages.md) | Next: [Part 17 — Functional Python](part_17_functional_python.md)*
