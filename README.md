# Compiler Design: Parsing Techniques in Python

A collection of Python implementations of the major **parsing techniques** studied in Compiler Design. Each program is a standalone, beginner-friendly script that demonstrates how a parser works, from simple top-down methods to full bottom-up LR parsers.

---

## Table of Contents

- [About the Project](#about-the-project)
- [Parsers Implemented](#parsers-implemented)
- [Repository Structure](#repository-structure)
- [Requirements](#requirements)
- [How to Run](#how-to-run)
- [Sample Grammar and Output](#sample-grammar-and-output)
- [Concepts at a Glance](#concepts-at-a-glance)
- [Author](#author)
- [License](#license)

---

## About the Project

Parsing (syntax analysis) is the second phase of a compiler. It takes the stream of tokens produced by the lexical analyzer and checks whether it follows the rules of the grammar, usually building a parse tree in the process.

This repository covers both families of parsers:

- **Top-Down Parsers**: start from the start symbol and derive the input string.
- **Bottom-Up Parsers**: start from the input string and reduce it back to the start symbol.

---

## Parsers Implemented

| #  | Parser                  | Category   | File                           |
|----|-------------------------|------------|--------------------------------|
| 1  | Recursive Descent       | Top-Down   | `01_recursive_descent.py`      |
| 2  | Predictive (LL(1))      | Top-Down   | `02_predictive_ll1.py`         |
| 3  | Backtracking            | Top-Down   | `03_backtracking.py`           |
| 4  | Shift-Reduce            | Bottom-Up  | `04_shift_reduce.py`           |
| 5  | Operator Precedence     | Bottom-Up  | `05_operator_precedence.py`    |
| 6  | SLR(1)                  | Bottom-Up  | `06_slr_parser.py`             |
| 7  | CLR(1) / LR(1)          | Bottom-Up  | `07_clr_parser.py`             |
| 8  | LALR(1)                 | Bottom-Up  | `08_lalr_parser.py`            |

---

## Repository Structure

```
compiler-design-parsers/
│
├── 01_recursive_descent.py
├── 02_predictive_ll1.py
├── 03_backtracking.py
├── 04_shift_reduce.py
├── 05_operator_precedence.py
├── 06_slr_parser.py
├── 07_clr_parser.py
├── 08_lalr_parser.py
├── README.md
└── LICENSE
```

---

## Requirements

- Python 3.8 or higher
- No external libraries required (standard library only)

Check your Python version:

```bash
python --version
```

---

## How to Run

1. **Clone the repository**

   ```bash
   git clone https://github.com/princerathore981/compiler-design-parsers.git
   cd compiler-design-parsers
   ```

2. **Run any program**

   ```bash
   python 01_recursive_descent.py
   python 02_predictive_ll1.py
   python 03_backtracking.py
   python 04_shift_reduce.py
   python 05_operator_precedence.py
   python 06_slr_parser.py
   python 07_clr_parser.py
   python 08_lalr_parser.py
   ```

3. **Enter the input string** when prompted, for example `id+id*id`.

> On Linux/macOS, use `python3` instead of `python` if needed.

---

## Sample Grammar and Output

Most programs are demonstrated on the classic expression grammar:

```
E -> E + T | T
T -> T * F | F
F -> ( E ) | id
```

(Top-down parsers use the left-recursion-free version of this grammar.)

**Example run**

```
Enter the input string: id+id*id
Input is ACCEPTED by the grammar
```

```
Enter the input string: id+*id
Input is REJECTED by the grammar
```

---

## Concepts at a Glance

### Top-Down Parsing

| Parser | Idea |
|--------|------|
| **Recursive Descent** | One recursive function per non-terminal; the call stack acts as the parse stack. |
| **Predictive (LL(1))** | Table-driven, non-recursive parser using FIRST and FOLLOW sets and a parsing table. Needs no backtracking. |
| **Backtracking** | Tries each production in turn; if one fails, it goes back and tries the next alternative. |

### Bottom-Up Parsing

| Parser | Idea |
|--------|------|
| **Shift-Reduce** | Uses a stack and input buffer; repeatedly *shifts* symbols onto the stack or *reduces* a handle to a non-terminal. |
| **Operator Precedence** | Uses precedence relations (`<`, `=`, `>`) between terminals to find handles. Works for operator grammars. |
| **SLR(1)** | LR(0) item sets with reductions decided by the FOLLOW set. Simplest LR parser. |
| **CLR(1)** | Canonical LR(1) items carry a lookahead, so it is the most powerful but has the largest tables. |
| **LALR(1)** | Merges CLR(1) states that share the same core. Table size close to SLR with power close to CLR. Used by tools like YACC. |

**Power of LR parsers:** `SLR(1) < LALR(1) < CLR(1)`

---

## Author

**Prince Rathore**
**2472170**
B.Tech, Computer Science & Engineering

- GitHub: [@princerathore981](https://github.com/princerathore981)

---

## License

This project is licensed under the [MIT License](LICENSE). Feel free to use it for learning and academic reference.

---

If this repository helped you, consider giving it a star.
