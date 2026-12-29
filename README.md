# Python for Beginners

Learn Python by reading short notebooks and running small scripts — core syntax first, then the data stack (NumPy, Pandas, Matplotlib, Seaborn), then the real-world bits nobody teaches you: file handling, serialization, exceptions, threading, CLIs.

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Good first issues](https://img.shields.io/github/issues/utk2103/Python-for-beginners/good%20first%20issue?label=good%20first%20issues&color=7057ff)](https://github.com/utk2103/Python-for-beginners/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> **Not sure where you stand?** Take the [level check quiz](https://pppwebapp.web.app/) first, then start at the matching step below.

---

## Quick start

```bash
git clone https://github.com/utk2103/Python-for-beginners.git
cd Python-for-beginners

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
jupyter lab                       # or: jupyter notebook
```

Scripts need no setup beyond the standard library unless their header says otherwise:

```bash
python scripts/BinarySearch.py
python scripts/argparse_1.py 7 3 multiply
```

---

## Learning path

Work top to bottom. Each notebook is self-contained, so you can also jump straight to a topic.

No install needed: the **Open in Colab** badge next to a notebook runs it in your browser. Notebooks that read files from `data/` need those files uploaded to Colab first.

### 1. Core Python
| Notebook | Covers |
|--|--|
| [Python basics](notebooks/Python%20basics.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Python%20basics.ipynb) | variables, numeric/str/bool types, operators, I/O |
| [Strings](notebooks/Strings.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Strings.ipynb) | slicing, immutability, everyday methods, `split`/`join`, f-strings |
| [Conditionals and booleans](notebooks/Conditionals%20and%20booleans.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Conditionals%20and%20booleans.ipynb) | `if`/`elif`/`else`, truthiness, comparison chaining |
| [Loops and iterators](notebooks/Loops%20and%20iterators.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Loops%20and%20iterators.ipynb) | `for`, `while`, `range`, iterators vs iterables |
| [Functions](notebooks/Function.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Function.ipynb) | arguments, defaults, return values, scope |
| [Lambda functions](notebooks/Lambda%20function.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Lambda%20function.ipynb) | anonymous functions, `map`/`filter`/`sorted(key=...)` |
| [Recursion](notebooks/Recursion.ipynb) | Base cases, tracing calls, nested data, and memoization with `functools.lru_cache`. |

### 2. Data structures
| Notebook | Covers |
|--|--|
| [Lists](notebooks/pc_list.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/pc_list.ipynb) | indexing, slicing, list methods, comprehensions |
| [Dictionaries](notebooks/Dictionaries.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Dictionaries.ipynb) | key/value access, iteration, nesting |
| [Tuples and sets](notebooks/Tuples_and_Sets.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Tuples_and_Sets.ipynb) | packing/unpacking, tuple vs list, set maths, fast membership |
| [Comprehensions](notebooks/Comprehensions.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Comprehensions.ipynb) | list/dict/set comprehensions, filtering, generator expressions |
| [Generators](notebooks/Generators.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Generators.ipynb) | `yield`, `next`, lazy pipelines, endless sequences |

### 3. Real-world Python
| Notebook | Covers |
|--|--|
| [Exception handling](notebooks/Exception%20handling%20.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Exception%20handling%20.ipynb) | `try`/`except`/`else`/`finally`, raising, custom errors |
| [File handling + serialization (1)](notebooks/File%20Handling%20%2B%20Serialization%20%26%20Deserialization-1.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/File%20Handling%20%2B%20Serialization%20%26%20Deserialization-1.ipynb) | reading/writing files, modes, context managers |
| [File handling + serialization (2)](notebooks/File%20Handling%20%2B%20Serialization%20%26%20Deserialization-2.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/File%20Handling%20%2B%20Serialization%20%26%20Deserialization-2.ipynb) | JSON and `pickle` round-trips |
| [Databases with SQLite](notebooks/SQLite.ipynb) | `sqlite3`, tables, CRUD, parameterized queries, filtering and grouping |
| [Decorators & namespaces](Decorators%20%26%20Namespaces/Decorators%20%26%20Namespaces.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/Decorators%20%26%20Namespaces/Decorators%20%26%20Namespaces.ipynb) | closures, `@decorator`, LEGB scope rules |
| [Context managers](notebooks/Context_Managers.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Context_Managers.ipynb) | what `with` does, `__enter__`/`__exit__`, `@contextmanager` |
| [Modules and packages](notebooks/Modules_and_Packages.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Modules_and_Packages.ipynb) | `import`, `__name__ == "__main__"`, packages, `venv`, `pip` |
| [Regular expressions](notebooks/Regular_Expressions.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Regular_Expressions.ipynb) | `re.search`/`findall`/`sub`, groups, greedy vs lazy |
| [Dates and times](notebooks/Dates_and_Times.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Dates_and_Times.ipynb) | `datetime`, `strftime`/`strptime`, `timedelta`, time zones |
| [Type hints](notebooks/Type_Hints.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Type_Hints.ipynb) | annotations, `list[int]`, `X \| None`, what is and is not enforced |
| [Testing](notebooks/Testing.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Testing.ipynb) | `assert`, testable functions, edge cases, `unittest` |

### 4. Object-oriented programming
| Notebook | Covers |
|--|--|
| [OOP 1](notebooks/Oops-1.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Oops-1.ipynb) | classes, objects, methods |
| [OOP 2](notebooks/Oops-2.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Oops-2.ipynb) | constructors, magic methods, `self` |
| [OOP 3](notebooks/Oops-3.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Oops-3.ipynb) → [3 updated](notebooks/Oops-3-updated.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Oops-3-updated.ipynb) | attribute access, reference variables, pass by reference, mutability |
| [OOP 4](notebooks/Oops-4.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Oops-4.ipynb) | encapsulation, collections of objects, static vs instance variables |
| [OOP 5](notebooks/Oops-5.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Oops-5.ipynb) | aggregation, inheritance, class diagrams, `super` |
| [OOP 6](notebooks/Oops-6.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Oops-6.ipynb) | types of inheritance, polymorphism, abstraction |
| [OOP design in practice](notebooks/OOP_Design_in_Practice.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/OOP_Design_in_Practice.ipynb) | `@dataclass`, dunder methods, `@property`, composition over inheritance, `Protocol`, ABCs |

### 5. Under the hood
| Notebook | Covers |
|--|--|
| [How CPython runs your code](notebooks/CPython_Internals_and_Concurrency.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/CPython_Internals_and_Concurrency.ipynb) | bytecode, reference counting, the GIL, threads vs processes, race conditions |
| [Is Python async?](notebooks/Asyncio_Is_Python_Async.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Asyncio_Is_Python_Async.ipynb) | coroutines, the event loop, `gather`, blocking calls, when async helps |
| [Decorators in real applications](notebooks/Decorators_in_Real_Applications.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Decorators_in_Real_Applications.ipynb) | timing, retry, caching, route registration, access control |

### 6. The data stack
| Notebook | Covers |
|--|--|
| [NumPy](notebooks/Numpy_Notes.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Numpy_Notes.ipynb) | arrays, dtypes, shapes, broadcasting, vectorised math |
| [Pandas](notebooks/Pandas_Notes.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Pandas_Notes.ipynb) | Series/DataFrame, selection, cleaning, grouping |
| [Matplotlib](notebooks/Matplotlib.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Matplotlib.ipynb) | figures, axes, line/bar/scatter, labels and legends |
| [Seaborn 1](notebooks/Seaborn%201.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Seaborn%201.ipynb) → [2](notebooks/Seaborn%202.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Seaborn%202.ipynb) → [3](notebooks/Seaborn%203.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Seaborn%203.ipynb) → [4](notebooks/Seaborn%204.ipynb) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/utk2103/Python-for-beginners/blob/main/notebooks/Seaborn%204.ipynb) | statistical plots, distributions, categorical plots, heatmaps |
| [Files and folders with pathlib](notebooks/Pathlib.ipynb) | Building paths with `/`, checking existence, reading/writing text, and finding files with `glob`. |

### 7. Runnable scripts
Algorithms and small programs in [`scripts/`](scripts/) — searching, sorting, recursion, CLIs, threading, `enum`. The full index with one-line descriptions and how to run each one is in [`docs/scripts.md`](docs/scripts.md).

---

## Repository structure

```
Python-for-beginners/
├── notebooks/                 # Interactive lessons, one topic per notebook
├── scripts/                   # Standalone runnable .py files
├── Decorators & Namespaces/   # Decorator + scope notebook
├── data/                      # Small sample files (txt, json, pkl) for practice
├── docs/                      # Extra guides (pdf2docx setup, Tower of Hanoi visual)
├── resources/                 # Reference PDFs, cheat sheets, notes
├── requirements.txt           # Notebook + data-stack dependencies
└── .github/                   # Issue and PR templates, CI checks
```

## Reference material

The [`resources/`](resources/) folder holds PDFs for when you want a second explanation: a Python cheat sheet, *Automate the Boring Stuff*, *Python Crash Course*, a list of built-in methods, and 52 practice Q&As.

---

## Contributing

New contributors are welcome, and this repo is a good place to make a first open-source PR.

1. Browse [good first issues](https://github.com/utk2103/Python-for-beginners/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
2. Comment on the one you want so nobody duplicates your work.
3. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the fork → branch → PR walkthrough and the style rules.

Ideas outside the open issues are welcome too — open an issue first so we can agree on the shape before you write code.

Stuck on a lesson or not sure where to start? Ask in [Discussions](https://github.com/utk2103/Python-for-beginners/discussions).

## License

[Apache License 2.0](LICENSE).

