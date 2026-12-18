# Skills

A living record of what I can do in Python today, what I am still learning, and where the proof is in this repo. Every skill links to the file that shows it. If a skill has no link, it does not belong on this page yet.

> **Self-assessed.** Levels are my own honest judgement, not a certification. The evidence links are there so you can judge for yourself.

---

## How to read this page

| Level | Meaning |
|---|---|
| 🟢 **Working** | I use it without looking things up, and the repo has code or notes that show it |
| 🟡 **Learning** | I understand the idea and have examples, but I still make mistakes or need references |
| ⚪ **Planned** | On the roadmap, not started yet. No claim is made |

Last reviewed: **December 2026**

---

## Summary

| Area | Level | Evidence |
|---|---|---|
| [Python fundamentals](#1-python-fundamentals) | 🟢 Working | [`curriculum/`](curriculum/) |
| [Data structures](#2-data-structures) | 🟢 Working | [`curriculum/`](curriculum/) |
| [Functions and scope](#3-functions-and-scope) | 🟢 Working | [`functions.md`](curriculum/functions.md) |
| [Error handling and files](#4-error-handling-and-files) | 🟢 Working | [`exception_handling.md`](curriculum/exception_handling.md), [`main.py`](experiments/projects/python/markdown-to-html/main.py) |
| [Object-oriented basics](#5-object-oriented-basics) | 🟡 Learning | [`OOPs-basic.md`](curriculum/OOPs-basic.md) |
| [NumPy](#6-numpy) | 🟢 Working | [`experiments/learning-codes/library/numpy/`](experiments/learning-codes/library/numpy/) |
| [Linear algebra with code](#7-linear-algebra-with-code) | 🟡 Learning | [`experiments/learning-codes/linalg/`](experiments/learning-codes/linalg/) |
| [SciPy](#8-scipy) | 🟡 Learning | [`experiments/learning-codes/library/scipy/`](experiments/learning-codes/library/scipy/), [`curriculum/scipy/`](curriculum/scipy/) |
| [Plotting and data (Matplotlib, pandas)](#9-plotting-and-data-matplotlib-pandas) | 🟡 Learning | [`library/matplotlib/`](experiments/learning-codes/library/matplotlib/), [`library/pandas/`](experiments/learning-codes/library/pandas/) |
| [Building a program](#10-building-a-program) | 🟡 Learning | [`SpendSense.py`](experiments/projects/numpy/SpendSense.py), [`main.py`](experiments/projects/python/markdown-to-html/main.py) |
| [Tooling and quality](#11-tooling-and-quality) | 🟡 Learning | [`ci.yml`](.github/workflows/ci.yml), [`Makefile`](Makefile) |
| [Git and GitHub](#12-git-and-github) | 🟢 Working | [commit history](https://github.com/yashvardhansingh442-dev/python-deep-dive/commits/main) |
| [Testing](#13-testing) | 🟡 Learning | [`test_inputs.py`](tests/test_inputs.py) |
| [Advanced Python](#14-advanced-python) | ⚪ Planned | see [roadmap](README.md#9-roadmap) |

---

## 1. Python fundamentals

🟢 **Working**

| Skill | What I can do | Evidence |
|---|---|---|
| Variables and naming | Create and reassign variables, explain that a name points to a value, follow naming rules | [`variable.md`](curriculum/variable.md), [`variable.py`](experiments/learning-codes/python/02_variable_and_types/variable.py) |
| Data types | Use `int`, `float`, `str`, `bool`, check types with `type()` | [`datatypes.md`](curriculum/datatypes.md), [`datatype_check.py`](experiments/learning-codes/python/02_variable_and_types/datatype_check.py) |
| Type casting | Convert between types, and know that implicit and explicit casting differ | [`typecasting.py`](experiments/learning-codes/python/01_basics/typecasting.py) |
| Operators | Arithmetic, comparison, logical and assignment operators; identity versus equality; operator precedence | [`operator.md`](curriculum/operator.md) |
| User input and output | Read with `input()`, format with f-strings | [`user_input.py`](experiments/learning-codes/python/01_basics/user_input.py), [`f_string.py`](experiments/learning-codes/python/03_strings/f_string.py), [`rectangle_area.py`](experiments/learning-codes/python/09_mini_projects/rectangle_area.py) |
| Conditionals | `if` / `elif` / `else`, nested conditions, truthy and falsy values, ternary expressions | [`conditionals.md`](curriculum/conditionals.md) |
| Loops | `for`, `while`, `break`, `continue`, loop `else`, nested loops | [`loops.md`](curriculum/loops.md) |

---

## 2. Data structures

🟢 **Working**

| Skill | What I can do | Evidence |
|---|---|---|
| Strings | Indexing, slicing, immutability, common methods, formatting | [`strings.md`](curriculum/strings.md) |
| Lists | Mutate in place, slice, use methods, copy safely, build lists with comprehensions | [`list.md`](curriculum/list.md), [`loops.md`](curriculum/loops.md) |
| Tuples | Use them as immutable sequences, unpack them | [`tuples.md`](curriculum/tuples.md) |
| Sets | Remove duplicates, test membership, use set operations | [`sets.md`](curriculum/sets.md) |
| Dictionaries | Add, update, remove, nest, merge, use dictionary comprehensions | [`dictionaries.md`](curriculum/dictionaries.md) |
| Choosing the right one | Explain when to use a list, tuple, set or dictionary and why | the notes above |

---

## 3. Functions and scope

🟢 **Working**

| Skill | What I can do | Evidence |
|---|---|---|
| Defining functions | Parameters, return values, default and keyword arguments | [`functions.md`](curriculum/functions.md) |
| Flexible arguments | `*args` and `**kwargs`, and combining argument types | [`functions.md`](curriculum/functions.md) |
| Scope | Explain the LEGB rule, use `global` and `nonlocal` | [`function-scope-closures-legb-rules.md`](curriculum/function-scope-closures-legb-rules.md) |
| Closures | Build a closure-based counter | same note |
| Input validation | Write small helpers that keep asking until the input is valid | [`SpendSense.py`](experiments/projects/numpy/SpendSense.py), [`inputs.py`](src/pydeep/inputs.py) (`read_days`, `read_numbers`, `read_income`) |

---

## 4. Error handling and files

🟢 **Working**

| Skill | What I can do | Evidence |
|---|---|---|
| Exceptions | `try` / `except` / `else` / `finally`, catching specific exceptions, reading the exception object | [`exception_handling.md`](curriculum/exception_handling.md) |
| Raising errors | Raise built-in exceptions and define custom ones | same note |
| File I/O | Open files with `with`, read and write text, handle missing files safely | [`files_io.md`](curriculum/files_io.md), [`main.py`](experiments/projects/python/markdown-to-html/main.py) |
| Defensive input | Reject bad values (non-numbers, negatives, wrong counts, `nan` and `inf`) instead of crashing | [`inputs.py`](src/pydeep/inputs.py), [`shopping_cart_list.py`](experiments/learning-codes/python/09_mini_projects/shopping_cart_list.py) |

---

## 5. Object-oriented basics

🟡 **Learning**

| Skill | What I can do | Evidence |
|---|---|---|
| Classes and objects | Define classes, `__init__`, instance methods | [`OOPs-basic.md`](curriculum/OOPs-basic.md) |
| Attributes | Tell class attributes from instance attributes | same note |
| Inheritance and encapsulation | Basic inheritance with `super()`, convention-based privacy | same note |
| Dunder methods | Implement `__eq__`, `__repr__` and `__str__`, and explain `==` versus `is` | [`dunder_eq.py`](experiments/learning-codes/python/07_oops/dunder_eq.py), [`OOPs-basic.md`](curriculum/OOPs-basic.md) |

**Still to learn:** `__hash__` (defining `__eq__` without it makes a class unhashable, so `Point` in `dunder_eq.py` cannot go in a set or be a dict key yet), properties, `__slots__`, abstract base classes, dataclasses, composition versus inheritance.

---

## 6. NumPy

🟢 **Working**

| Skill | What I can do | Evidence |
|---|---|---|
| Creating arrays | 0-D, 1-D and multi-dimensional arrays, `ndim` and `shape` | [`array_0d.py`](experiments/learning-codes/library/numpy/01_array_and_dimensions/array_0d.py), [`array_1d.py`](experiments/learning-codes/library/numpy/01_array_and_dimensions/array_1d.py), [`array_nd.py`](experiments/learning-codes/library/numpy/01_array_and_dimensions/array_nd.py) |
| Indexing and slicing | Index across several dimensions, slice with steps, reverse | [`slicing.py`](experiments/learning-codes/library/numpy/02_indexing_and_slicing/slicing.py), [`indexing_nd.py`](experiments/learning-codes/library/numpy/02_indexing_and_slicing/indexing_nd.py) |
| Vectorized math | Scalar and element-wise arithmetic, math functions without loops | [`arithmetic_scalar.py`](experiments/learning-codes/library/numpy/03_operations_and_broadcasting/arithmetic_scalar.py), [`element_wise_arithmetic.py`](experiments/learning-codes/library/numpy/03_operations_and_broadcasting/element_wise_arithmetic.py), [`arithmetic_vector.py`](experiments/learning-codes/library/numpy/03_operations_and_broadcasting/arithmetic_vector.py) |
| Aggregation | Sum, mean, standard deviation, variance, min, max, argmin, argmax, along an axis | [`aggregate_function.py`](experiments/learning-codes/library/numpy/03_operations_and_broadcasting/aggregate_function.py) |
| Broadcasting | Explain the shape rules and use them on `(1, n)` and `(n, 1)` arrays | [`broadcasting.py`](experiments/learning-codes/library/numpy/04_randoms/broadcasting.py) |
| Filtering | Boolean masks, comparison operators, `np.where` | [`filtering.py`](experiments/learning-codes/library/numpy/02_indexing_and_slicing/filtering.py), [`comp_operator.py`](experiments/learning-codes/library/numpy/03_operations_and_broadcasting/comp_operator.py) |
| Random numbers | Seeded generators, random integers, floats and uniform values | [`random_numbers.py`](experiments/learning-codes/library/numpy/04_randoms/random_numbers.py), [`uniform_rng.py`](experiments/learning-codes/library/numpy/04_randoms/uniform_rng.py) |
| Reference and practice | Wrote a full NumPy guide and worked through a tutorial and workbook; the 100 exercises are partly done | [`NumPy.md`](curriculum/numpy/NumPy.md), [`Numpy-tutorial.ipynb`](experiments/learning-codes/library/numpy/notebooks/Numpy-tutorial.ipynb), [`Numpy-workbook.ipynb`](experiments/learning-codes/library/numpy/notebooks/Numpy-workbook.ipynb), [`100_Numpy_exercises.ipynb`](experiments/learning-codes/library/numpy/notebooks/100_Numpy_exercises.ipynb) |

**Still to learn:** structured arrays, `np.einsum`, memory layout and views versus copies, performance profiling.

---

## 7. Linear algebra with code

🟡 **Learning**

| Skill | What I can do | Evidence |
|---|---|---|
| Vectors and matrices | Add, subtract and scale vectors; dot products, magnitude and the angle between vectors; build matrices, transpose, multiply (`@`), and show that `A @ B` is not `B @ A` and that `*` is element-wise | [`vector_addition.py`](experiments/learning-codes/linalg/01_vectors/vector_addition.py), [`dot_products.py`](experiments/learning-codes/linalg/01_vectors/dot_products.py), [`vector_magnitude.py`](experiments/learning-codes/linalg/01_vectors/vector_magnitude.py), [`vector_operation_and_angles.py`](experiments/learning-codes/linalg/01_vectors/vector_operation_and_angles.py), [`matrix_intro.py`](experiments/learning-codes/linalg/02_matrices/matrix_intro.py), [`matrix_operation.py`](experiments/learning-codes/linalg/02_matrices/matrix_operation.py) |
| Solving systems | Solve a 2x2 system by elimination and back-substitution, then check it with `np.linalg.solve` and a determinant ratio (Cramer's rule) | [`elimination_2x2.py`](experiments/learning-codes/linalg/03_linear_systems/elimination_2x2.py), [`solve_and_cramers_rule.py`](experiments/learning-codes/linalg/03_linear_systems/solve_and_cramers_rule.py) |
| Classifying systems | Tell whether a 2x2 system has one, none or infinitely many solutions | [`classify_2x2_system.py`](experiments/learning-codes/linalg/03_linear_systems/classify_2x2_system.py) |
| Visualizing equations | Plot a line and mark its intercepts with Matplotlib | [`plot_linear_equations.py`](experiments/learning-codes/linalg/03_linear_systems/plot_linear_equations.py) |
| Cost of algorithms | Time a recursive determinant against NumPy, and count how elimination work grows like n³/3 | [`determinant_benchmarks.py`](experiments/learning-codes/linalg/04_determinants_and_complexity/determinant_benchmarks.py), [`elimination_complexity.py`](experiments/learning-codes/linalg/04_determinants_and_complexity/elimination_complexity.py) |

**Still to learn:** row exchanges and pivoting (`classify_2x2_system.py` stops when the first coefficient is 0), systems larger than 2x2, my own code experiments for eigenvalues, decompositions (LU, QR, SVD, Cholesky) and numerical stability. The SciPy notes in [Module 2](curriculum/scipy/Module%2002%20-%20Linear-algebra/) explain these topics, but `experiments/learning-codes/linalg/` does not yet have experiments that prove them, so no claim is made.

---

## 8. SciPy

🟡 **Learning**

| Skill | What I can do | Evidence |
|---|---|---|
| Importing SciPy | Import submodules, alias them, and import a single function | [`how-to-import.ipynb`](experiments/learning-codes/library/scipy/notebooks/how-to-import.ipynb) |
| Optimization basics | Minimize a function with `minimize` and `minimize_scalar` | [`how-to-import.ipynb`](experiments/learning-codes/library/scipy/notebooks/how-to-import.ipynb) |
| Sparse matrices | Build a sparse matrix from coordinates with `csr_array` | [`main.ipynb`](experiments/learning-codes/library/scipy/notebooks/main.ipynb) |
| NumPy foundations for SciPy | Revise arrays, indexing, broadcasting and `np.linalg.solve` before using SciPy | [`Numpy-refresher.ipynb`](experiments/learning-codes/library/scipy/notebooks/Numpy-refresher.ipynb) |

**Study material, not a skill claim:** I have written SciPy course notes for [Foundations](curriculum/scipy/Module%2000%20-%20Foundations.md), [Special functions](curriculum/scipy/Module%2001%20-%20Special%20-functions.md) and [Linear algebra](curriculum/scipy/Module%2002%20-%20Linear-algebra/Solving-and-measuring.md) (three phases). Each skill above moves up only when there is code in the repo that uses it.

**Still to learn:** statistics, interpolation, integration, and the code experiments that go with the linear algebra notes.

---

## 9. Plotting and data (Matplotlib, pandas)

🟡 **Learning**

| Skill | What I can do | Evidence |
|---|---|---|
| Basic charts | Line, bar, pie, scatter and histogram plots | [`pyplot_intro.py`](experiments/learning-codes/library/matplotlib/01_basics_and_styling/pyplot_intro.py), [`bar_charts.py`](experiments/learning-codes/library/matplotlib/02_chart_types/bar_charts.py), [`pie_charts.py`](experiments/learning-codes/library/matplotlib/02_chart_types/pie_charts.py), [`scatter_plot.py`](experiments/learning-codes/library/matplotlib/02_chart_types/scatter_plot.py), [`histograms.py`](experiments/learning-codes/library/matplotlib/02_chart_types/histograms.py) |
| Plot styling | Titles, labels, grid lines and subplots | [`labels_and_titles.py`](experiments/learning-codes/library/matplotlib/01_basics_and_styling/labels_and_titles.py), [`grid_lines.py`](experiments/learning-codes/library/matplotlib/01_basics_and_styling/grid_lines.py), [`subplots.py`](experiments/learning-codes/library/matplotlib/03_layouts/subplots.py) |
| Figure and axes model | Explain the difference and use the object-oriented `fig, ax` style | [`Plotting-matplotlib.ipynb`](experiments/learning-codes/library/matplotlib/notebooks/Plotting-matplotlib.ipynb) |
| pandas basics | Create a Series with labels, use `.loc` and `.iloc`, build a Series from a dictionary, build a DataFrame with row labels and add a row, filter a Series with a condition | [`series_intro.py`](experiments/learning-codes/library/pandas/01_series_and_dataframes/series_intro.py), [`dataframe.py`](experiments/learning-codes/library/pandas/01_series_and_dataframes/dataframe.py), [`filtering.py`](experiments/learning-codes/library/pandas/03_filtering/filtering.py), [`series_from_dict.py`](experiments/learning-codes/library/pandas/01_series_and_dataframes/series_from_dict.py) |
| Reading files | Load CSV and JSON with `read_csv` and `read_json`, locate the data file next to the script with `pathlib`, and print every row with `to_string()` | [`importing.py`](experiments/learning-codes/library/pandas/02_data_io/importing.py), [`import_json.py`](experiments/learning-codes/library/pandas/02_data_io/import_json.py) |

**Still to learn:** pandas beyond the basics (grouping, merging, cleaning, writing files), and using either library inside a project.

---

## 10. Building a program

🟡 **Learning**

| Skill | What I can do | Evidence |
|---|---|---|
| Structuring a script | Split a program into small functions with docstrings | [`SpendSense.py`](experiments/projects/numpy/SpendSense.py), [`main.py`](experiments/projects/python/markdown-to-html/main.py) |
| Combining inputs into arrays | Turn several validated inputs into a `(days, categories)` NumPy array with `np.column_stack` | [`SpendSense.py`](experiments/projects/numpy/SpendSense.py) |
| Planning in small steps | Build the input layer first, then the report | [README roadmap](README.md#9-roadmap) |
| Entry point | Use `main()` and `if __name__ == "__main__":` | [`SpendSense.py`](experiments/projects/numpy/SpendSense.py), [`main.py`](experiments/projects/python/markdown-to-html/main.py) |
| Separating logic from I/O | Input helpers take `input_fn`/`output_fn`, so they can be tested | [`inputs.py`](src/pydeep/inputs.py) |

**Still to learn:** command-line arguments, packaging a small tool, and finishing a project end to end (`SpendSense` still has no report, and `markdown-to-html` only wraps the raw text in an HTML page; it does not convert Markdown syntax yet).

---

## 11. Tooling and quality

🟡 **Learning**

| Skill | What I can do | Evidence |
|---|---|---|
| Project layout | `src/` layout, `pyproject.toml`, optional dependency groups | [`pyproject.toml`](pyproject.toml), [`src/pydeep/`](src/pydeep/) |
| Linting and formatting | Configure and run `ruff`; `src/` and `tests/` are clean and formatted, but `ruff check .` still reports 15 issues in older study scripts, so the CI lint step fails until they are fixed | [`pyproject.toml`](pyproject.toml), [`ci.yml`](.github/workflows/ci.yml) |
| Type checking | Run `mypy --strict` on a package | [`Makefile`](Makefile) |
| Automation | Write a GitHub Actions workflow with a Python version matrix that runs lint, format check, `mypy --strict` and tests with an 85% coverage gate | [`ci.yml`](.github/workflows/ci.yml) |
| Task running | Wrap common commands in a `Makefile` | [`Makefile`](Makefile) |
| Virtual environments | Create and use a `.venv` | [`Makefile`](Makefile) |

**Still to learn:** keeping CI green (fix the remaining lint, then treat a red build as a stop-the-line event), pre-commit hooks, a link checker for the docs, building and publishing a package.

---

## 12. Git and GitHub

🟢 **Working**

| Skill | What I can do | Evidence |
|---|---|---|
| Daily workflow | Commit in small steps with clear messages and push to GitHub | [commit history](https://github.com/yashvardhansingh442-dev/python-deep-dive/commits/main) |
| Repository hygiene | Maintain a `.gitignore`, a license, and a readable README | [`.gitignore`](.gitignore), [`LICENSE`](LICENSE), [`README.md`](README.md) |
| Line endings | Keep them consistent with `.gitattributes` | [`.gitattributes`](.gitattributes) |

---

## 13. Testing

🟡 **Learning**

| Skill | What I can do | Evidence |
|---|---|---|
| Writing tests | Write `pytest` tests with plain `assert` and descriptive names | [`test_inputs.py`](tests/test_inputs.py), [`test_package.py`](tests/test_package.py) |
| Parametrized tests | Run one test over many bad inputs with `@pytest.mark.parametrize` | [`test_inputs.py`](tests/test_inputs.py) |
| Testing code that reads input | Replace `input()` and `print()` with scripted fakes, so no keyboard is needed | [`test_inputs.py`](tests/test_inputs.py) (`scripted`, `run`) |
| Edge cases | Cover tricky inputs such as `"²"`, `nan` and `inf` | [`test_inputs.py`](tests/test_inputs.py) |
| Coverage | Measure branch coverage and enforce a minimum in CI | [`pyproject.toml`](pyproject.toml), [`ci.yml`](.github/workflows/ci.yml) |

The suite has 22 tests: 21 for `pydeep.inputs` and one version smoke test.

**Still to learn:** fixtures, testing files and exceptions, mocking, testing numerical code, and testing beyond `pydeep.inputs` (coverage is 100% there only because the package is small).

---

## 14. Advanced Python

⚪ **Planned**

No claims yet. These are the topics I intend to study and then write up with experiments:

- Decorators and descriptors
- Generators and iterators
- The Python data model and memory (references, mutability, `id`, the garbage collector)
- Reading bytecode with `dis`
- Concurrency: threads, processes, the GIL, `asyncio`
- Profiling and performance (`cProfile`, `timeit`)
- Type hints in depth (generics, protocols)
- Web frameworks: [`experiments/learning-codes/framework/Django/`](experiments/learning-codes/framework/Django/) holds only the generated starter project, so I make no claim here yet

---

## Current focus

1. Finish `SpendSense`: summary report, then use the income value it already collects.
2. Move reusable pieces into `src/pydeep/` with real tests, including fixtures.
3. Make CI green: fix the 15 `ruff check .` issues in `experiments/learning-codes/` and `markdown-to-html`, then add a link checker so evidence links in this file cannot drift again.
4. Start the debugging casebook: small broken examples, the cause and the fix.

---

## How this page is kept honest

- A skill is only listed if a file in this repo shows it, and the evidence link must resolve. Files get renamed, so links are re-checked at every review.
- A skill moves from 🟡 to 🟢 only when I have used it in a project, not just in an example.
- Course notes I have written are study material. They do not count as a skill until code in the repo uses the idea.
- When I find I was wrong about something, I change the level and say why.
- Corrections are welcome: open an issue if a claim here does not match the evidence.
