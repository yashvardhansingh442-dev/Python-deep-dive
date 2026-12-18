# Python Deep Dive

[![CI](https://github.com/yashvardhansingh442-dev/python-deep-dive/actions/workflows/ci.yml/badge.svg)](https://github.com/yashvardhansingh442-dev/python-deep-dive/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active%20learning-orange)

**Learning Python properly, in public.** This repository documents my journey from Python basics to how the language and its scientific ecosystem work under the hood—keeping the notes, experiments, projects, mistakes, and fixes together in one place.

It is written for two readers: **me**, because explaining a concept clearly is the fastest way to test whether I actually understand it, and **you**, if you are learning Python and want to see how real understanding is built step by step rather than just a polished final result.

*Last updated: December 2026.*

---

## Table of Contents

1. [Why This Repo Exists](#1-why-this-repo-exists)
2. [How the Learning Loop Works](#2-how-the-learning-loop-works)
3. [What Is in the Repo Today](#3-what-is-in-the-repo-today)
4. [Curriculum & Study Notes](#4-curriculum--study-notes)
5. [Experiments & Projects](#5-experiments--projects)
6. [How to Use This Repo](#6-how-to-use-this-repo)
7. [Run It Yourself](#7-run-it-yourself)
8. [Quality, Testing & CI](#8-quality-testing--ci)
9. [Roadmap](#9-roadmap)
10. [Contributing & License](#10-contributing--license)

---

## 1. Why This Repo Exists

Most learning resources fall into one of two extremes:

- **Neat tutorials** that hide every mistake. You finish them feeling confident, then freeze in front of a blank editor.
- **Code dumps** with no explanation. You see the final script, but not why it was written that way or what broke along the way.

Real learning happens in the middle: you read an idea, write a small script to test it, hit an unexpected bug, and figure out why. This repository keeps that entire loop visible so every topic connects from **concept → experiment → project → tested reusable code**.

---

## 2. How the Learning Loop Works

Every topic follows a five-step workflow:

```text
1. Read & explain  ->  Write the concept in plain words      (curriculum/ & docs/)
2. Experiment      ->  Run small scripts to test edge cases  (experiments/learning-codes/)
3. Build           ->  Apply it in a small real program      (experiments/projects/)
4. Extract         ->  Move reusable logic into a package    (src/pydeep/)
5. Verify          ->  Lock behavior in with automated tests (tests/ & CI)
```

---

## 3. What Is in the Repo Today

| Folder / File | Purpose | Current Contents |
|---|---|---|
| [`curriculum/`](curriculum/) | Beginner-friendly notes with runnable examples | 15 core Python notes, NumPy guide, SciPy Modules 0–2 |
| [`experiments/learning-codes/`](experiments/learning-codes/) | Hands-on practice scripts and notebooks | 100 Python study scripts, 8 Jupyter notebooks, and a generated Django starter project |
| [`experiments/projects/`](experiments/projects/) | Small programs built from what I learn | 2 projects (`SpendSense`, `markdown-to-html`) |
| [`docs/`](docs/) | Reference books, research papers, and reading notes | 6 books, 14 papers, 12 paper summaries |
| [`src/pydeep/`](src/pydeep/) | Reusable, strictly typed Python package | Validated CLI input helpers (`inputs.py`) |
| [`tests/`](tests/) | Automated `pytest` suite | 22 tests (100% coverage on `src/pydeep/`) |
| [`SKILLS.md`](SKILLS.md) | Honest self-assessment linked to repo evidence | Reviewed alongside the roadmap |

```text
python-deep-dive/
├── curriculum/                        # Topic notes & guides (Markdown)
│   ├── *.md                           # 15 core Python notes
│   ├── numpy/NumPy.md                 # Complete NumPy guide
│   └── scipy/                         # SciPy course (Modules 0 to 2)
├── docs/                              # Study references & paper summaries
│   ├── books/                         # Reference textbooks
│   └── research-paper/                # Foundational papers + Markdown notes
├── experiments/
│   ├── learning-codes/                # Practice scripts & notebooks
│   │   ├── python/                    # Basics, control flow, strings, small apps
│   │   ├── linalg/                    # Vectors, matrices, elimination, determinants
│   │   ├── library/                   # NumPy, Matplotlib, pandas, SciPy
│   │   └── framework/Django/          # Django starter project
│   └── projects/
│       ├── numpy/SpendSense.py        # CLI expense tracker (in progress)
│       └── python/markdown-to-html/   # Basic Markdown-to-HTML wrapper
├── src/pydeep/                        # Reusable, typed package
├── tests/                             # Automated pytest suite
├── .github/workflows/ci.yml           # GitHub Actions CI pipeline
├── Makefile                           # Common dev commands (Linux/macOS)
├── pyproject.toml                     # Package, ruff, mypy & pytest config
├── README.md
└── SKILLS.md
```

---

## 4. Curriculum & Study Notes

Each core note explains **what the concept is**, shows **short runnable examples**, and calls out **common beginner pitfalls**:

| Area | Notes |
|---|---|
| **Basics** | [Variables](curriculum/variable.md) · [Data types](curriculum/datatypes.md) · [Operators](curriculum/operator.md) |
| **Control flow** | [Conditionals](curriculum/conditionals.md) · [Loops](curriculum/loops.md) |
| **Data structures** | [Strings](curriculum/strings.md) · [Lists](curriculum/list.md) · [Tuples](curriculum/tuples.md) · [Sets](curriculum/sets.md) · [Dictionaries](curriculum/dictionaries.md) |
| **Functions & scope** | [Functions](curriculum/functions.md) · [Scope, closures & LEGB](curriculum/function-scope-closures-legb-rules.md) |
| **Files & errors** | [File I/O](curriculum/files_io.md) · [Exception handling](curriculum/exception_handling.md) |
| **Objects** | [OOP basics](curriculum/OOPs-basic.md) |

### Longer Guides

- [**NumPy: The Complete Guide**](curriculum/numpy/NumPy.md) — Arrays, indexing, broadcasting, linear algebra, random numbers, and vectorization patterns.
- **SciPy Course (in progress):**
  - [Module 0: Foundations](curriculum/scipy/Module%2000%20-%20Foundations.md) — Setup, NumPy refresher, reading docs, `scipy.constants`
  - [Module 1: Special Functions](curriculum/scipy/Module%2001%20-%20Special%20-functions.md) — Gamma/beta, error/Bessel functions, `logsumexp`, `softmax`
  - **Module 2: Linear Algebra** — [Solving & measuring](curriculum/scipy/Module%2002%20-%20Linear-algebra/Solving-and-measuring.md) · [Decompositions](curriculum/scipy/Module%2002%20-%20Linear-algebra/Decompositions.md) · [Least squares & matrix functions](curriculum/scipy/Module%2002%20-%20Linear-algebra/Least-Squares-Matrix-Functions-and-Applications.md)

---

## 5. Experiments & Projects

### Experiments ([`experiments/learning-codes/`](experiments/learning-codes/))

- **`python/`** — Variables, typecasting, f-strings, loops, conditionals, and small CLI exercises (calculator, shopping cart, compound interest).
- **`linalg/`** — Vectors, matrices, Gaussian elimination, and timing recursive determinants vs. `np.linalg.solve`.
- **`library/`** — Hands-on scripts and notebooks for **NumPy**, **Matplotlib**, **pandas**, and **SciPy**.
- **`framework/Django/`** — Starter project from following the Django tutorial (kept as a learning checkpoint).

### Projects ([`experiments/projects/`](experiments/projects/))

1. **SpendSense** ([`experiments/projects/numpy/SpendSense.py`](experiments/projects/numpy/SpendSense.py)) — A CLI spending tracker built with NumPy.
   - *Done:* Collects validated daily expenses across four categories (`Food`, `Transportation`, `Entertainment`, `Bills`) and monthly income into a `(days, categories)` array using [`pydeep.inputs`](src/pydeep/inputs.py).
   - *Next:* Build the summary report (category totals, highest-spend day, savings vs. income) with unit tests.
2. **Markdown to HTML** ([`experiments/projects/python/markdown-to-html/main.py`](experiments/projects/python/markdown-to-html/main.py)) — A minimal file-reading and HTML-template generator using `pathlib`. It currently wraps the raw Markdown text in an HTML page (`white-space: pre-wrap`); converting headings, emphasis and lists is the next step.

---

## 6. How to Use This Repo

- **If you are learning Python:** Read a note in [`curriculum/`](curriculum/), run the matching scripts in [`experiments/learning-codes/`](experiments/learning-codes/), break them on purpose, and try building a small script before reading [`SpendSense.py`](experiments/projects/numpy/SpendSense.py).
- **If you are reviewing my work:** Check [`curriculum/`](curriculum/) for how I explain concepts, [`src/pydeep/`](src/pydeep/) and [`tests/`](tests/) for how I structure tested code, and [`SKILLS.md`](SKILLS.md) for an honest breakdown of current strengths and gaps.

---

## 7. Run It Yourself

Requires **Python 3.11 or newer**.

### Linux / macOS (`make`)

```bash
git clone https://github.com/yashvardhansingh442-dev/python-deep-dive.git
cd python-deep-dive
make install     # creates .venv and installs the package + dev tools
make check       # runs ruff, mypy --strict on src/, and pytest
```

Run SpendSense:

```bash
.venv/bin/python experiments/projects/numpy/SpendSense.py
```

<details>
<summary>All available Makefile commands (<code>make help</code>)</summary>

| Command | What it does |
|---|---|
| `make install` | Create `.venv` and install editable package with `[dev]` extras |
| `make lint` | Lint the repo with `ruff` |
| `make format` | Auto-format and apply safe `ruff` fixes |
| `make typecheck` | Run `mypy --strict src/` |
| `make test` | Run `pytest` |
| `make cov` | Run `pytest` with branch coverage (fails under 85%) |
| `make check` | Run lint, typecheck, and tests (CI also runs the format check and the coverage gate) |
| `make clean` | Remove caches and build artifacts |

</details>

### Windows (PowerShell)

The `Makefile` assumes `.venv/bin/`, so on Windows use `.venv\Scripts\` directly:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\pip install -e ".[dev]"
.\.venv\Scripts\ruff check .
.\.venv\Scripts\mypy --strict src/
.\.venv\Scripts\pytest
.\.venv\Scripts\python experiments\projects\numpy\SpendSense.py
```

---

## 8. Quality, Testing & CI

Every push and pull request runs [GitHub Actions CI](.github/workflows/ci.yml) on **Python 3.11 and 3.12**:

- **`ruff check .`** for linting and import sorting
- **`ruff format --check src/ tests/`** for consistent formatting on the package and tests
- **`mypy --strict src/`** for strict type checking on the reusable package
- **`pytest --cov=src/pydeep --cov-fail-under=85`** for the 22 unit tests in [`tests/`](tests/) (currently 100% statement and branch coverage on `src/pydeep/`)

**Known issue:** `ruff check .` currently reports 15 lint issues in older study scripts under `experiments/learning-codes/` and in `markdown-to-html/main.py` (13 are auto-fixable with `ruff check --fix .`). Until they are fixed, the lint step, and therefore the CI badge, fails even though format check, `mypy --strict` and the tests pass. `src/` and `tests/` are clean.

---

## 9. Roadmap

| Phase | Focus | Status |
|---|---|---|
| **1. Foundations** | Core Python notes and beginner scripts | Done |
| **2. Numerical Python** | NumPy guide, linear algebra scripts, SciPy Modules 0–2 | In progress |
| **3. First real project** | Finish `SpendSense` summary report and tests | In progress |
| **4. Package & tests** | Extract reusable helpers into `src/pydeep/` | In progress (`inputs.py` + 22 tests) |
| **5. Debugging casebook** | Small broken examples with failing tests, root causes, and fixes | Planned |
| **6. Rebuild to understand** | Custom LRU cache and `dataclass` implementations tested against stdlib | Planned |
| **7. Under the hood** | Bytecode (`dis`), memory model, GIL, and `asyncio` notes + experiments | Planned |
| **8. Repo polish** | Fix the 15 remaining lint issues to turn CI green, add a doc link checker (evidence links in `SKILLS.md` drifted after folder renames), finish the `markdown-to-html` converter | Planned |

---

## 10. Contributing & License

Feedback, corrections, and topic suggestions are welcome—open an issue or pull request if you spot an error in a note or a better way to explain something.

Original code, tests, and curriculum notes are licensed under the [MIT License](LICENSE). Third-party books and papers in [`docs/`](docs/) remain the property of their respective authors and publishers and are included for personal educational reference only.
