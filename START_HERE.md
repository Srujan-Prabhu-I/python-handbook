# Start Here — Your Python Mastery Prep

**You finished Parts 1–6.** This page is your command center from **Part 7 → 25**.

---

## One-Time Setup (30 minutes)

```bash
cd /path/to/python_handbook
python3 -m venv .venv
source .venv/bin/activate
python3 -c "from nexusmart import CUSTOMERS, ORDERS; print(len(CUSTOMERS), len(ORDERS))"
```

| File | Purpose |
|------|---------|
| [part_00_before_python.md](part_00_before_python.md) | Install + study rules (skim if done) |
| [nexusmart.py](nexusmart.py) | Shared dataset for all exercises |
| [PRACTICE_SOLUTIONS.md](PRACTICE_SOLUTIONS.md) | Answers **after** you try problems |
| [README.md](README.md) | Full table of contents |

Create a lab folder for scripts:

```bash
mkdir -p ~/python-handbook-lab/{scripts,reports,output}
```

---

## Parts 1–6 — Same Format as Part 7+

Foundation chapters now include **Prerequisites**, **Learning Objectives**, **Worked Examples**, **Practice Problems**, **Interview Questions**, **Professional Notes**, and **What's Next** — not only revision checklists.

Re-skim any part you rushed; do its **Practice Problems** before Part 7.

---

## Foundation Recap (Parts 1–6) — Self-Check

Before Part 7, you should **explain aloud** (no notes):

| # | Question | Part |
|---|----------|------|
| 1 | Source → bytecode → PVM — what runs when? | 2 |
| 2 | Variable vs object — what does `b = a` do for a list? | 3 |
| 3 | `is` vs `==` — when is each correct? | 3 |
| 4 | All falsy values? | 4 |
| 5 | Why `0.1 + 0.2 != 0.3`? | 4 |
| 6 | What does `and` / `or` return (not just True/False)? | 5 |
| 7 | `join` vs `+=` in a loop — why? | 6 |

**If any answer is weak:** re-read that part's revision checklist (1 day max), then continue.

---

## Study Rules (Non-Negotiable)

1. **Read → type → break → practice** — never read-only.  
2. **Finish Practice Problems** before the next part.  
3. **Check solutions only after** a real attempt ([PRACTICE_SOLUTIONS.md](PRACTICE_SOLUTIONS.md)).  
4. **One part at a time** — Part 7 is long; split across 3–4 sessions.  
5. **Part 12 and Part 20 are milestones** — do not rush them.

---

## Your Path: Part 7 → 25 (9–10 weeks)

Assume **~12–15 hours/week**. Adjust pace as needed.

### Week 1 — Collections & control (Parts 7–8)

| Day | Part | Focus | Gate |
|-----|------|-------|------|
| 1–2 | **7** | Lists, dicts, sets, **namedtuple**, defaultdict, Counter | 6 practice problems done |
| 3 | **7** | Re-read shallow/deep copy + hash tables | Can draw dict lookup |
| 4–5 | **8** | Truthiness, guards, `match-case` | 5 practice problems done |

### Week 2 — Loops & functions (Parts 9–10)

| Day | Part | Focus | Gate |
|-----|------|-------|------|
| 1–2 | **9** | `for`, `enumerate`, `zip`, batching | Implement `batched()` |
| 3–5 | **10** | LEGB, closures, decorators | Write `@log_duration` |

### Week 3 — Idiomatic Python (Parts 11–12)

| Day | Part | Focus | Gate |
|-----|------|-------|------|
| 1 | **11** | Comprehensions + generator expressions | Revenue via `sum(gen)` |
| 2–4 | **12** | **Iterators & generators** (critical) | Lazy order-processing generator |
| 5 | — | Mini-project: stream-filter-sum orders (service layer) | No list of all rows in memory |

### Week 4 — Professional core (Parts 13–15)

| Day | Part | Focus | Gate |
|-----|------|-------|------|
| 1–2 | **13** | Exceptions, retry patterns | Custom exception hierarchy |
| 3–4 | **14** | CSV, JSON, NDJSON, encoding | Export completed orders CSV |
| 5 | **15** | venv, imports, packages | `nexusmart` importable package |

### Week 5 — OOP & style (Parts 16–17)

| Day | Part | Focus | Gate |
|-----|------|-------|------|
| 1–3 | **16** | Classes, dataclasses | `@dataclass OrderLine` |
| 4–5 | **17** | map, filter, reduce pipelines | Functional revenue sum |

### Week 6 — Performance & stdlib (Parts 18–19)

| Day | Part | Focus | Gate |
|-----|------|-------|------|
| 1–2 | **18** | Big-O, memory | Pick list vs set for 1M ids |
| 3–5 | **19** | pathlib, datetime, itertools, typing | 3 practice problems |

### Week 7 — Capstone (Part 20)

| Day | Focus | Gate |
|-----|-------|------|
| 1–3 | Read Part 20 + build **Project 1** (order report service) | `reports/` output + structured logs |
| 4–5 | **Project 2** or **3** (validation quarantine or idempotent write) | See Part 20 rubric |

### Week 8 — Next tools (Parts 21–23)

| Day | Part | Focus |
|-----|------|-------|
| 1–2 | **21** | FastAPI / web framework readiness checklist |
| 3 | **22** | Background jobs: queues, cron, retries, idempotency |
| 4 | **23** | Async I/O and concurrent request handling bridge |
| 5 | — | Install FastAPI; expose Week 7 report as a simple GET endpoint |

### Week 9 — Mastery (Parts 24–25)

| Day | Part | Focus |
|-----|------|-------|
| 1–2 | **24** | Every bug — write broken + fixed version |
| 3–5 | **25** | Cheat sheets + 30 interview Qs aloud |
| 6–7 | **25** | Timed capstone: data engineering service logic from scratch in 90 min |

---

## Part 7 — Start Today

Open [part_07_collections_data_structures.md](part_07_collections_data_structures.md).

**Session 1 goals (2–3 hours):**

1. Read §7.1 Lists — run over-allocation `sys.getsizeof` demo.  
2. Read §7.2 Tuples + **Named tuples** (full section).  
3. Do practice #1–#3 with `nexusmart.py`.

**Session 2 goals:**

1. §7.3 Sets + frozenset.  
2. §7.4 Dicts + defaultdict + Counter.  
3. Practice #4–#6 + worked revenue example.

---

## Milestones Checklist

- [ ] Part 7 practice complete  
- [ ] Part 12 generator pipeline works  
- [ ] Part 14 writes CSV/JSON from NexusMart  
- [ ] Part 20 data engineering capstone Project 1 shipped  
- [ ] Part 21 FastAPI-readiness checklist ticked  
- [ ] Part 24 — can explain all 11 bugs  
- [ ] Part 25 — 30 interview questions without notes  

---

## When You're Stuck

| Symptom | Action |
|---------|--------|
| Code works but feels magical | Re-read Part 3 for that topic |
| `KeyError` / `None` bugs | Part 7 `get()` + Part 8 `is not None` |
| Memory blows up | Part 11–12 generators |
| Slow membership tests | Part 7 sets vs lists |
| Interview in 2 weeks | Part 25 + Part 24 only, skip deep 19 |

---

## After This Handbook

| Next | When |
|------|------|
| **FastAPI** | After Part 21 checklist |
| **SQL Mastery Handbook** | Parallel or after Part 14 (essential for data engineering) |
| **PostgreSQL + SQLAlchemy** | After SQL basics + Part 16 OOP |
| **Redis / Celery** | After Part 22 + one Part 20 project |
| **Docker + deployment** | After first working API |


---

**Open Part 7 now.** Good luck — you've already built the hardest foundation (Parts 2–6).

*Handbook version 2.0 · June 2026*
