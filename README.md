
<div align="center">

# SIFT
### A Simple Language for Data Scientists

**COMPILER DESIGN PROJECT**

Phase 01 · Lexical Analysis  
Phase 02 · Syntax Analysis

<br>

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Phase 1](https://img.shields.io/badge/Phase_1-Completed-2E8B57?style=flat-square)
![Phase 2](https://img.shields.io/badge/Phase_2-Implemented-2E8B57?style=flat-square)
![SLR](https://img.shields.io/badge/Parser-SLR(1)-007ACC?style=flat-square)
![Project](https://img.shields.io/badge/Academic-6C63FF?style=flat-square)

<br>

*A lightweight compiler front-end designed to transform*
*source code into structured lexical and syntactic information.*

---

**Overview** · **Features** · **Architecture** · **Parsing** · **Installation** · **Testing**

</div>

<br>

## 01 — Project Overview

**Sift** is a simple programming language designed to make data analysis more accessible through readable, structured commands.

This project is developed as part of the **Compilers** course at Imam Mohammad Ibn Saud Islamic University.

The current implementation covers two phases:

| Phase | Description |
|:---|:---|
| **Phase 01 — Lexical Analysis** | Token recognition, symbol table construction, and lexical error detection |
| **Phase 02 — Syntax Analysis** | SLR(1) parsing, grammar validation, parsing trace, and parse tree construction |

The application provides an interactive interface built with Streamlit, allowing users to write or select Sift programs and inspect both lexical and syntactic analysis results.

<br>

## 02 — Core Features

### Phase 01 — Lexical Analysis

| Feature | Description |
|:---|:---|
| **Lexical Scanning** | Reads and analyzes Sift source code |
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
| **Parse Tree** | Represents the hierarchical grammatical structure |
| **Syntax Error Detection** | Reports the line, found token, and expected tokens |
| **Interactive Testing** | Provides valid and invalid sample programs |

<br>

## 03 — System Architecture

```text
              Sift Source Code
                     |
                     v
              Lexical Analyzer
                     |
          +----------+----------+
          |          |          |
          v          v          v
        Tokens     Symbol     Lexical
                   Table      Errors
          |
          v
    Token Conversion
          |
          v
      SLR(1) Parser <----- ACTION & GOTO
          |
    +-----+------+---------+
    |            |         |
    v            v         v
 Parsing       Parse     Syntax
  Trace        Tree      Errors
```

### 3.1 Lexical Analyzer

**File:** `scanner.py`

Processes source code using regular expressions and identifies its lexical elements.

### 3.2 Syntax Analyzer

**File:** `parser.py`

Implements a table-driven SLR(1) parser using a stack and shift-reduce operations.

### 3.3 Parsing Table

**File:** `parsing_table.py`

Contains the ACTION and GOTO dictionaries used by the parser.

### 3.4 Table Conversion

**Files:** `convert_table.py` and `Sift_SLR_Table.xlsx`

Converts the Excel-based SLR parsing table into Python dictionaries.

### 3.5 User Interface

**File:** `app.py`

Integrates lexical and syntax analysis into a single interactive Streamlit application.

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

- Identifiers begin with a letter and have a maximum length of 16 characters.
- Numeric values contain 1–10 digits before an optional decimal part.
- Keywords are recognized after identifier matching.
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
| **Parsing Stack** | Stores grammar symbols and parser states |

### Parser Operations

| Operation | Description |
|:---|:---|
| **Shift** | Moves the current token onto the stack |
| **Reduce** | Applies a grammar production |
| **Accept** | Indicates successful syntax analysis |
| **Error** | Stops parsing and reports an unexpected token |

### Token Conversion

| Scanner Token | Parser Terminal |
|:---|:---|
| `IDENTIFIER` | `ID` |
| `NUMBER` | `NUMLIT` |
| `TEXT` | `STRLIT` |
| `=` | `ASSIGN` |
| Comparison operators | `RELOP` |
| `number` | `NUMBER_T` |
| `text` | `TEXT_T` |

### Parsing Trace

The parser records the following information at each step:

| Column | Description |
|:---|:---|
| **Step** | Current parsing step |
| **Stack** | Current parser stack |
| **Input** | Remaining input tokens |
| **Action** | Selected parsing operation |

<br>

## 06 — Error Handling

### Lexical Errors

| Error Category | Example | Description |
|:---|:---|:---|
| Unknown Symbol | `@` | Unrecognized character |
| Malformed Number | `12abc` | Invalid numeric format |
| Unclosed Text | `"Hello` | Missing closing quotation mark |
| Long Identifier | `verylongidentifiername` | Identifier exceeds 16 characters |

### Syntax Errors

| Error Category | Example |
|:---|:---|
| Missing Expression | `let x =` |
| Missing End | Program without `end` |
| Unexpected Token | Invalid token sequence |
| Missing Parenthesis | Incomplete expression |

When a syntax error occurs, the parser reports:

- Source line number
- Found token
- Expected tokens

The parser stops at the first syntax error. Syntax analysis is skipped when lexical errors are detected.

<br>

## 07 — Graphical User Interface

The Streamlit interface integrates both compiler phases into one application.

### Interface Components

- Source code editor
- Sample program selector
- Load Sample button
- Run Compiler button
- Total token counter

### Result Tabs

| Tab | Description |
|:---|:---|
| **Tokens** | Token type, lexeme, and line number |
| **Symbol Table** | Identifiers and their first occurrence |
| **Lexical Errors** | Detected lexical errors |
| **Parse** | Parsing trace, parse tree, and syntax errors |

<br>

## 08 — Technology Stack

| Technology | Role |
|:---|:---|
| **Python** | Core compiler implementation |
| **Regular Expressions** | Lexical pattern recognition |
| **SLR(1)** | Syntax analysis |
| **Streamlit** | Web-based user interface |
| **Pandas** | Tabular presentation of results |
| **OpenPyXL** | Excel parsing table conversion |
| **Git & GitHub** | Version control and repository management |

<br>

## 09 — Getting Started

### Prerequisites

Make sure Python is installed on your machine.

### Installation

**Step 1 — Clone the repository**

```bash
git clone https://github.com/ghadhalomar-arch/Sift-Compiler.git
cd Sift-Compiler
```

**Step 2 — Install dependencies**

```bash
python -m pip install streamlit pandas openpyxl
```

**Step 3 — Launch the application**

```bash
python -m streamlit run app.py
```

**Step 4 — Run the compiler**

1. Select a sample program or write your own Sift code.
2. Click **Load Sample** if using a predefined program.
3. Click **Run Compiler**.
4. Explore the lexical analysis results.
5. Open the **Parse** tab to inspect the syntax analysis results.

### Optional — Regenerate the Parsing Table

```bash
python convert_table.py
```

The parsing table is already available in `parsing_table.py`, so regeneration is not required for normal use.

<br>

## 10 — Testing and Examples

### Test Case 01 — Arithmetic Expressions

```text
analysis Calculations
let x = 10
let y = 5
let result = (x + y) * 2
show result
end
```

**Expected Result:** Parsing successful.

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

**Expected Result:** Parsing successful.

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

**Expected Result:** Parsing successful.

### Test Case 04 — Missing Expression

```text
analysis Test
let x =
end
```

**Expected Result:** Syntax Error.

### Test Case 05 — Missing End

```text
analysis Test
let x = 10
show x
```

**Expected Result:** Syntax Error.

### Test Summary

| Test Case | Category | Expected Result |
|:---|:---|:---:|
| Arithmetic Expressions | Valid | Accepted |
| Filtering and Sorting | Valid | Accepted |
| Conditional Statements | Valid | Accepted |
| Missing Expression | Invalid | Rejected |
| Missing End | Invalid | Rejected |

> **Note:** The current implementation performs lexical and syntax analysis only. Sift programs are analyzed but not executed.

<br>

## 11 — Project Structure

```text
Sift-Compiler/
│
├── scanner.py             # Lexical analyzer
├── parser.py              # SLR(1) parser
├── parsing_table.py       # ACTION and GOTO dictionaries
├── convert_table.py       # Excel table conversion
├── Sift_SLR_Table.xlsx    # SLR parsing table
├── app.py                 # Streamlit application
└── README.md              # Project documentation
```

<br>

## 12 — Development Roadmap

| Phase | Scope | Progress |
|:---|:---|:---:|
| **01** | Lexical Analysis | Completed |
| **02** | Syntax Analysis — SLR(1) Parser | Implemented |
| **03** | Semantic Analysis & Code Generation | Future Work |

<br>

## 13 — Academic Information

| | |
|:---|:---|
| **Project** | Sift — A Simple Language for Data Scientists |
| **Course** | CS1313 — Compilers |
| **University** | Imam Mohammad Ibn Saud Islamic University |
| **Department** | Computer Science |
| **Current Phase** | Phase 2 — Syntax Analysis |
| **Programming Language** | Python |
| **Parser Type** | SLR(1) |

<br>

---

<div align="center">

### SIFT COMPILER

**Phase 01 — Lexical Analysis**

**Phase 02 — Syntax Analysis**

*Computer Science · Compiler Design*

Imam Mohammad Ibn Saud Islamic University

<br>

![Project Status](https://img.shields.io/badge/PROJECT-PHASE_2_IMPLEMENTED-6C63FF?style=for-the-badge)

</div>
