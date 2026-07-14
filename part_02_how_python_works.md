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

*Previous: [Part 1 — Introduction to Python](part_01_introduction.md) | Next: [Part 3 — Variables, Objects, and References](part_03_variables_objects_references.md)*
