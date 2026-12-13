<div align="center">

# SIFT
### A Simple Language for Data Scientists

**COMPILER DESIGN PROJECT**

Phase 01 · Lexical Analysis  
Phase 02 · Syntax Analysis  
Phase 03 · Semantic Analysis & Code Generation

<br>

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Phase 1](https://img.shields.io/badge/Phase_1-Completed-2E8B57?style=flat-square)
![Phase 2](https://img.shields.io/badge/Phase_2-Completed-2E8B57?style=flat-square)
![Phase 3](https://img.shields.io/badge/Phase_3-Completed-2E8B57?style=flat-square)
![SLR](https://img.shields.io/badge/Parser-SLR(1)-007ACC?style=flat-square)
![Project](https://img.shields.io/badge/Academic-6C63FF?style=flat-square)

<br>

*A lightweight compiler designed for readable and structured data analysis.*

---

**Overview** · **Features** · **Architecture** · **Semantic Analysis** · **Installation** · **Testing**

</div>

<br>

## 01 — Project Overview

**Sift** is a simple programming language designed to make data analysis more accessible through readable and structured commands.

This project was developed as part of the **Compilers** course at Imam Mohammad Ibn Saud Islamic University.

The project covers three phases:

| Phase | Description |
|:---|:---|
| **Phase 01 — Lexical Analysis** | Token recognition, symbol table construction, and lexical error detection |
| **Phase 02 — Syntax Analysis** | SLR(1) parsing, grammar validation, parsing trace, and parse tree construction |
| **Phase 03 — Semantic Analysis & Code Generation** | Semantic validation, type checking, symbol table management, and code generation |

<br>

## 02 — Core Features

### Phase 01 — Lexical Analysis

| Feature | Description |
|:---|:---|
| **Lexical Scanning** | Analyzes Sift source code |
| **Token Recognition** | Identifies six token categories |
| **Token Classification** | Displays token type, lexeme, and line number |
| **Symbol Table** | Records identifiers and their first occurrence |
| **Error Detection** | Detects invalid lexical patterns |
| **Line Tracking** | Reports the location of lexical errors |

### Phase 02 — Syntax Analysis

| Feature | Description |
|:---|:---|
| **SLR(1) Parser** | Validates source code against the Sift grammar |
| **Token Conversion** | Converts scanner tokens into grammar terminals |
| **ACTION & GOTO Tables** | Controls parsing decisions and state transitions |
| **Shift-Reduce Parsing** | Processes tokens using a stack-based algorithm |
| **Parsing Trace** | Displays each parsing step |
| **Parse Tree** | Represents the grammatical structure |
| **Syntax Error Detection** | Reports unexpected tokens and expected terminals |

### Phase 03 — Semantic Analysis & Code Generation

| Feature | Description |
|:---|:---|
| **Semantic Analysis** | Validates the meaning of Sift programs |
| **Semantic Symbol Table** | Maintains identifier and data type information |
| **Type Checking** | Determines expression and variable types |
| **Type Rules** | Defines valid combinations of operand types |
| **Type Error Detection** | Reports incompatible data types |
| **Code Generation** | Translates Sift programs into target code |
| **GUI Integration** | Displays compiler analysis results |

<br>

## 03 — System Architecture

```mermaid
flowchart TD
    A[Sift Source Code] --> B[Lexical Analyzer]
    B --> C[Tokens]
    B --> D[Lexical Errors]
    C --> E[SLR Parser]
    F[ACTION and GOTO Tables] --> E
    E --> G[Parse Tree]
    E --> H[Syntax Errors]
    G --> I[Semantic Analyzer]
    I --> J[Semantic Symbol Table]
    I --> K[Type Checking]
    I --> L[Semantic Errors]
    I --> M[Code Generation]
    M --> N[Generated Code]
```

### Compiler Components

| Component | File |
|:---|:---|
| Lexical Analyzer | `scanner.py` |
| Syntax Analyzer | `parser.py` |
| Parsing Table | `parsing_table.py` / Excel table |
| Parse Tree | `parse_tree.py` |
| Semantic Analyzer | `semantic.py` |
| Semantic Symbol Table | `symbol_table.py` |
| Code Generator | `code_generator.py` |
| User Interface | `app.py` |

<br>

## 04 — Token Specification

| Token Class | Description | Example |
|:---|:---|:---|
| `KEYWORD` | Reserved language words | `analysis`, `load`, `show` |
| `IDENTIFIER` | User-defined names | `students`, `total` |
| `NUMBER` | Integer or decimal values | `100`, `78.5` |
| `TEXT` | Double-quoted strings | `"students.csv"` |
| `OPERATOR` | Arithmetic and comparison operators | `+`, `=`, `>=` |
| `DELIMITER` | Structural punctuation | `(`, `)`, `,`, `.` |

### Scanner Rules

- Identifiers begin with a letter.
- Identifiers have a maximum length of 16 characters.
- Numeric values contain 1–10 digits before an optional decimal part.
- Comments beginning with `#` are ignored.
- Tokens are matched using the longest-match principle.
- Identifiers are stored in lowercase.

<br>

## 05 — SLR(1) Syntax Analysis

The syntax analyzer validates the sequence of tokens produced by the lexical analyzer according to the Sift grammar.

### Grammar and Parsing Components

| Component | Description |
|:---|:---|
| **Grammar** | 35 productions, including the augmented production |
| **LR(0) States** | 83 states |
| **FIRST & FOLLOW** | Sets used in SLR table construction |
| **ACTION Table** | Determines shift, reduce, accept, and error actions |
| **GOTO Table** | Determines transitions for non-terminal symbols |
| **Parsing Stack** | Maintains parsing information |

### Parser Operations

| Operation | Description |
|:---|:---|
| **Shift** | Processes the current input token |
| **Reduce** | Applies a grammar production |
| **Accept** | Indicates successful syntax analysis |
| **Error** | Reports an unexpected token |

### Parsing Trace

| Column | Description |
|:---|:---|
| **Step** | Current parsing step |
| **Stack** | Current parser stack |
| **Input** | Remaining input tokens |
| **Action** | Selected parsing operation |

<br>

## 06 — Semantic Analysis

Semantic analysis checks the meaning of a program after successful syntax analysis.

### Semantic Symbol Table

The semantic symbol table maintains information about declared identifiers and their associated data types.

### Type Checking

The `get_type()` function determines the data type of literals, identifiers, and arithmetic expressions.

During variable declaration, the inferred type is stored in the semantic symbol table.

### Type Rules

| Expression | Result Type |
|:---|:---:|
| Numeric literal | `number` |
| Text literal | `text` |
| number + number | `number` |
| number - number | `number` |
| number * number | `number` |
| number / number | `number` |
| Arithmetic with text | Type Error |

### Type Error Detection

Arithmetic operations require numeric operands. Incompatible operand types are reported as semantic errors with their corresponding line numbers.

### Code Generation

The code generation component translates Sift programs into target code after the required analysis stages.

<br>

## 07 — Error Handling

The compiler provides error detection across its analysis phases.

### Lexical Errors

| Error Category | Example |
|:---|:---|
| Unknown Symbol | `@` |
| Malformed Number | `12abc` |
| Unclosed Text | `"Hello` |
| Long Identifier | `verylongidentifiername` |

### Syntax Errors

| Error Category | Example |
|:---|:---|
| Missing Expression | `let x =` |
| Missing End | Program without `end` |
| Unexpected Token | Invalid token sequence |
| Missing Parenthesis | Incomplete expression |

### Semantic Errors

| Error Category | Description |
|:---|:---|
| Undeclared Identifier | Use of an identifier before declaration |
| Type Error | Incompatible operand types |

<br>

## 08 — Graphical User Interface

The application provides an interactive interface built with Streamlit.

### Interface Components

- Source code editor
- Sample program selector
- Load Sample button
- Run Compiler button
- Token counter
- Lexical analysis results
- Parsing trace and parse tree
- Semantic symbol table
- Problem reporting
- Code generation results

<br>

## 09 — Technology Stack

| Technology | Role |
|:---|:---|
| **Python** | Core compiler implementation |
| **Regular Expressions** | Lexical pattern recognition |
| **SLR(1)** | Syntax analysis |
| **Streamlit** | Interactive user interface |
| **Pandas** | Tabular presentation of results |
| **OpenPyXL** | Excel parsing table processing |
| **Matplotlib** | Visualization |
| **Git & GitHub** | Version control and collaboration |

<br>

## 10 — Getting Started

### Prerequisites

Make sure Python is installed on your machine.

### Step 1 — Clone the Repository

```bash
git clone https://github.com/ghadhalomar-arch/Sift-Compiler.git
cd Sift-Compiler
```

### Step 2 — Install Dependencies

```bash
python -m pip install streamlit pandas openpyxl matplotlib
```

### Step 3 — Launch the Phase 3 Application

```bash
cd My_Sift_Code
python -m streamlit run app.py
```

### Step 4 — Run the Compiler

1. Write a Sift program or select a sample.
2. Click **Load Sample** if using a predefined program.
3. Click **Run Compiler**.
4. Explore the lexical, syntactic, and semantic analysis results.

<br>

## 11 — Testing and Examples

### Test Case 01 — Arithmetic Expressions

```text
analysis Calculations
let x = 10
let y = 5
let result = (x + y) * 2
show result
end
```

**Expected Result:** Successful analysis.

### Test Case 02 — Filtering and Sorting

```text
analysis StudentGrades
load students from "students.csv" with (name text, score number)
keep students where score >= 60
sort students by score desc
let total = count(students)
show total
end
```

**Expected Result:** Valid program.

### Test Case 03 — Conditional Statements

```text
analysis GradeCheck
let score = 85
if score >= 60 then
    show "Passed"
otherwise
    show "Failed"
done
end
```

**Expected Result:** Valid program.

### Test Case 04 — Valid Type Checking

```text
analysis Test
let x = 10
let y = "Hello"
let z = x + 5
end
```

**Expected Semantic Symbol Table:**

| Variable | Data Type |
|:---|:---:|
| x | number |
| y | text |
| z | number |

### Test Case 05 — Invalid Type Checking

```text
analysis Test
let x = "Hello" * 5
end
```

**Expected Result:** Type Error.

### Test Case 06 — Missing Expression

```text
analysis Test
let x =
end
```

**Expected Result:** Syntax Error.

### Test Summary

| Test Case | Category | Expected Result |
|:---|:---|:---:|
| Arithmetic Expressions | Valid | Accepted |
| Filtering and Sorting | Valid | Accepted |
| Conditional Statements | Valid | Accepted |
| Valid Type Checking | Valid | Accepted |
| Invalid Type Checking | Semantic Error | Rejected |
| Missing Expression | Syntax Error | Rejected |

<br>

## 12 — Project Structure

Key files in the Phase 3 implementation:

```text
My_Sift_Code/
│
├── scanner.py
├── parser.py
├── parse_tree.py
├── semantic.py
├── symbol_table.py
├── code_generator.py
└── app.py
```

<br>

## 13 — Development Roadmap

| Phase | Scope | Progress |
|:---|:---|:---:|
| **01** | Lexical Analysis | Completed |
| **02** | Syntax Analysis | Completed |
| **03** | Semantic Analysis & Code Generation | Completed |

<br>

## 14 — Academic Information

| | |
|:---|:---|
| **Project** | Sift — A Simple Language for Data Scientists |
| **Course** | CS1313 — Compilers |
| **University** | Imam Mohammad Ibn Saud Islamic University |
| **Department** | Computer Science |
| **Programming Language** | Python |
| **Parser Type** | SLR(1) |
| **Project Status** | Completed |

<br>

---

<div align="center">

### SIFT COMPILER

**Phase 01 — Lexical Analysis**

**Phase 02 — Syntax Analysis**

**Phase 03 — Semantic Analysis & Code Generation**

*From Source Code to Generated Code.*

<br>

*Computer Science · Compiler Design*

Imam Mohammad Ibn Saud Islamic University

<br>

![Project Status](https://img.shields.io/badge/PROJECT-COMPLETED-2E8B57?style=for-the-badge)

</div>
