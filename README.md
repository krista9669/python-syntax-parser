# Python Syntax Parser

This project is a python-based syntax parser validates the syntax of common python programming constructs using *Lexical Analysis*, *Parsing* and *Regular Expressions*

---

## Project Overview

This parser analyzes Python statements and determines whether they conform to predefined syntax rules. The project demonstrates fundamental compiler design concepts such as:

- Lexical Analysis
- Syntax Analysis
- Abstract Syntax Tree (AST) Representation
- Semantic Validation

The parser currently supports validation of five common Python constructs:

1. Variable Declarations
2. If Statements
3. For Loops
4. While Loops
5. Function Declarations

---

## Features

### Variable Declaration Validation

Validates statements such as:

```python
x = 10
name = "Krishi"
_count = 25
```

### If Statement Validation

Validates statements such as:

```python
if x > 5:
if count != 0:
```

### For Loop Validation

Validates statements such as:

```python
for i in range(10):
for i in range(1,10):
for i in range(1,10,2):
```

### While Loop Validation

Validates statements such as:

```python
while x < 10:
while count != 0:
```

### Function Declaration Validation

Validates statements such as:

```python
def add(a,b):
def display(name):
def fun():
```

---

## Project Structure

```text
python-syntax-parser/
│
├── test_input/
│   ├── valid.txt
│   └── invalid.txt
│
├── ast_nodes.py
├── lexer.py
├── parser.py
├── semantic_analyzer.py
├── main.py
├── .gitignore
└── README.md
```

### File Description

| File | Purpose |
|--------|----------|
| `main.py` | Entry point of the application |
| `lexer.py` | Performs lexical analysis and tokenization |
| `parser.py` | Validates syntax using regular expressions |
| `ast_nodes.py` | Defines AST node structures |
| `semantic_analyzer.py` | Performs semantic validation |
| `valid.txt` | Contains sample valid test cases |
| `invalid.txt` | Contains sample invalid test cases |

---

## Working Principle

### Step 1: Lexical Analysis

The lexer reads the input statement and breaks it into tokens

Example:

```python
for i in range(10):
```

Tokens:

```text
for
i
in
range(10):
```

---

### Step 2: Syntax Analysis

The parser checks whether the statement matches the corresponding syntax pattern using regular expressions

Example:

```python
def add(a,b):
```

The parser verifies:

- Presence of `def`
- Valid function name
- Proper parameter list
- Trailing colon

---

### Step 3: Semantic Analysis

The semantic analyzer determines whether the parsed statement is valid and returns:

```text
Valid Syntax
```

or

```text
Invalid Syntax
```

---

## Installation

### Prerequisites

- Python 3.x

Verify installation:

```bash
python --version
```

---

## Running the Project

Clone the repository:

```bash
git clone https://github.com/krista9669/python-syntax-parser.git
```

Move into the project directory:

```bash
cd python-syntax-parser
```

Run the application:

```bash
python main.py
```

---

## Sample Execution

```text
===== PYTHON SYNTAX PARSER =====

1. Variable Declaration
2. If Statement
3. For Loop
4. While Loop
5. Function Declaration
6. Exit

Enter choice: 3

Enter statement:
for i in range(10):

Valid Syntax
```

---

## Test Cases

### Valid Inputs

```python
x = 10
if x > 5:
for i in range(10):
while count != 0:
def add(a,b):
```

### Invalid Inputs

```python
1x = 10
if x > 5
for i range(10):
while :
def 123abc():
```
