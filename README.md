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
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Phase 1](https://img.shields.io/badge/Phase_1-Completed-2E8B57?style=flat-square)
![Phase 2](https://img.shields.io/badge/Phase_2-Completed-2E8B57?style=flat-square)
![Phase 3](https://img.shields.io/badge/Phase_3-Implemented-2E8B57?style=flat-square)
![SLR](https://img.shields.io/badge/Parser-SLR(1)-007ACC?style=flat-square)
![Project](https://img.shields.io/badge/Academic-6C63FF?style=flat-square)

<br>

*A lightweight compiler designed to transform readable data analysis programs into executable Python code.*

---

**Overview** · **Features** · **Architecture** · **Parsing** · **Semantic Analysis** · **Installation** · **Testing**

</div>

<br>

## 01 — Project Overview

**Sift** is a simple programming language designed to make data analysis more accessible through readable and structured commands.

This project is developed as part of the **Compilers** course at Imam Mohammad Ibn Saud Islamic University.

The implementation covers three phases:

| Phase | Description |
|:---|:---|
| **Phase 01 — Lexical Analysis** | Token recognition, symbol table construction, and lexical error detection |
| **Phase 02 — Syntax Analysis** | SLR(1) parsing, grammar validation, parsing trace, and parse tree construction |
| **Phase 03 — Semantic Analysis and Code Generation** | Scope management, type checking, Python code generation, and execution |

The application provides an interactive interface built with Streamlit, allowing users to write Sift programs, upload CSV files, inspect compiler results, and execute valid programs.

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

### Phase 03 — Semantic Analysis and Code Generation

| Feature | Description |
|:---|:---|
| **Scope Management** | Manages global, block, and column scopes |
| **Semantic Symbol Table** | Stores identifier information and inferred types |
| **Type Inference** | Determines variable types from assigned expressions |
| **Type Checking** | Validates data types in expressions and operations |
| **Assignment Validation** | Prevents incompatible variable reassignment |
| **Comparison Validation** | Detects incompatible comparison operands |
| **Built-in Functions** | Validates function arguments and return types |
| **Table Validation** | Checks table declarations and column references |
| **Code Generation** | Translates Sift programs into Python code |
| **Execution** | Executes generated Python code |
| **Data Visualization** | Supports bar and line charts |

<br>

## 03 — System Architecture

```mermaid
flowchart TD
    A[Sift Source Code] --> B[Lexical Analyzer]
    B --> C[Tokens]
    C --> D[SLR Parser]
    D --> E[Parse Tree]
    E --> F[Semantic Analyzer]
    F --> G[Semantic Symbol Table]
    F --> H[Code Generator]
    H --> I[Python Code]
    I --> J[Execution]
    J --> K[Results and Charts]

    B -.-> L[Lexical Errors]
    D -.-> M[Syntax Errors]
    F -.-> N[Semantic Errors]
    J -.-> O[Execution Errors]
```

Each compiler phase processes the output of the previous phase. If an error is detected, compilation stops at the corresponding stage.

<br>

## 04 — Sift Language Specification

### Reserved Keywords

Sift contains 22 reserved keywords.

```text
analysis  end       load      from
with      let       keep      where
sort      by        asc       desc
show      plot      bar       line
if        then      otherwise done
number    text
```

### Token Categories

| Category | Examples |
|:---|:---|
| Keyword | analysis, let, show |
| Identifier | students, score, total |
| Number | 10, 85, 3.14 |
| Text | "Hello", "students.csv" |
| Operator | +, -, *, /, =, >= |
| Delimiter | (, ), comma, dot |

### Operators

| Category | Operators |
|:---|:---|
| Arithmetic | `+` `-` `*` `/` |
| Assignment | `=` |
| Relational | `==` `!=` `<` `>` `<=` `>=` |

### Lexical Rules

- Identifiers begin with a letter.
- Identifiers contain a maximum of 16 characters.
- Numeric literals support integers and decimal numbers.
- Text literals are enclosed in double quotation marks.
- Comments begin with `#`.
- Sift is case-insensitive.

### Supported Statements

| Statement | Purpose |
|:---|:---|
| `analysis ... end` | Defines a Sift program |
| `load` | Loads data from a CSV file |
| `let` | Declares a variable |
| Assignment | Updates an existing variable |
| `keep` | Filters table rows |
| `sort` | Sorts a table by a column |
| `show` | Displays values or table data |
| `plot` | Generates a bar or line chart |
| `if ... then ... done` | Executes conditional statements |
| `otherwise` | Defines an alternative conditional block |

<br>

## 05 — Syntax Analysis

### Context-Free Grammar

The Sift grammar consists of 35 numbered productions, including the augmented production.

```text
S'       → program
program  → ANALYSIS ID stmts END

stmts    → stmts stmt
         | ε

stmt     → LOAD ID FROM STRLIT WITH ( cols )
         | LET ID ASSIGN expr
         | ID ASSIGN expr
         | KEEP ID WHERE cond
         | SORT ID BY ID order
         | SHOW expr
         | PLOT kind ID ID BY ID
         | IF cond THEN stmts DONE
         | IF cond THEN stmts OTHERWISE stmts DONE

cols     → cols , col
         | col

col      → ID type

type     → NUMBER_T
         | TEXT_T

order    → ASC
         | DESC

kind     → BAR
         | LINE

cond     → expr RELOP expr

expr     → expr + term
         | expr - term
         | term

term     → term * factor
         | term / factor
         | factor

factor   → NUMLIT
         | STRLIT
         | ID
         | ID ( ID . ID )
         | ID ( ID )
         | ( expr )
```

### Token Conversion

Scanner tokens are converted into grammar terminals before parsing.

| Scanner Token | Grammar Terminal |
|:---|:---|
| IDENTIFIER | ID |
| NUMBER | NUMLIT |
| TEXT | STRLIT |
| Assignment operator | ASSIGN |
| Relational operator | RELOP |
| number keyword | NUMBER_T |
| text keyword | TEXT_T |
| Other keywords | Uppercase keyword |

### SLR(1) Parsing

The parser uses ACTION and GOTO tables to determine the appropriate parsing operation.

| Action | Description |
|:---|:---|
| Shift | Reads the next token and moves to a new state |
| Reduce | Applies a grammar production |
| GOTO | Determines the next state after reduction |
| Accept | Indicates successful parsing |
| Error | Indicates an invalid token sequence |

### Parsing Trace

The parsing trace displays the following information:

- Step number.
- Parser stack.
- Remaining input.
- Parsing action.

### Parse Tree

The parser constructs a hierarchical representation of the program according to the grammar productions.

The parse tree is used as input for semantic analysis and code generation.

<br>

## 06 — Semantic Analysis

Semantic analysis checks the meaning and correctness of a syntactically valid Sift program before execution.

### Scope Management

| Scope | Description |
|:---|:---|
| Global Scope | Stores global variables and tables |
| Block Scope | Stores variables declared inside conditional blocks |
| Column Scope | Stores columns belonging to a specific table |

The semantic analyzer checks that identifiers are declared before use and prevents duplicate declarations within the same scope.

### Semantic Symbol Table

Each semantic symbol table entry contains:

| Attribute | Description |
|:---|:---|
| Name | Identifier name |
| Kind | Variable, table, or column |
| Type | Data type |
| Scope | Declaration scope |
| Line | Declaration line number |

### Type Checking

Type checking ensures that data types are used correctly in expressions and operations.

The `get_type()` function determines expression types and stores inferred variable types in the semantic symbol table.

### Type Rules

| Expression / Operation | Result Type / Rule |
|:---|:---|
| Numeric literal | number |
| String literal | text |
| number + number | number |
| number - number | number |
| number * number | number |
| number / number | number |
| text + text | text |
| text + number | text |
| number + text | text |
| Using -, *, / with text | Type Error |
| Variable reassignment | Same type required |
| Comparison between different types | Type Error |
| count(table) | number |
| mean, sum, min, max (numeric column) | number |
| Numeric functions with a text column | Type Error |

### Built-in Functions

| Function | Description | Return Type |
|:---|:---|:---|
| `count(table)` | Returns the number of rows | number |
| `mean(table.column)` | Calculates the average | number |
| `sum(table.column)` | Calculates the total | number |
| `min(table.column)` | Returns the minimum value | number |
| `max(table.column)` | Returns the maximum value | number |

The semantic analyzer validates table references and ensures that numeric functions receive numeric columns.

<br>

## 07 — Code Generation and Execution

After successful lexical, syntax, and semantic analysis, the code generator translates Sift programs into Python code.

The generated code uses pandas for data processing and matplotlib for data visualization.

### Translation Examples

| Sift Operation | Python Equivalent |
|:---|:---|
| Variable declaration | Python variable assignment |
| Arithmetic expression | Python arithmetic expression |
| Text concatenation | String conversion and concatenation |
| load | CSV reading |
| keep | DataFrame filtering |
| sort | DataFrame sorting |
| count | len() |
| mean | mean() |
| sum | sum() |
| min | min() |
| max | max() |
| show | Display output |
| plot | Matplotlib visualization |

### Sift Example

```text
analysis Test
let x = "Hello"
let y = x + " World"
show y
end
```

### Generated Python Code

```python
x = 'Hello'
y = (str(x) + str(' World'))
show(y)
```

### Expected Output

```text
Hello World
```

<br>

## 08 — Error Handling

The compiler detects errors at different stages of compilation and execution.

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

The parser reports the source line number, found token, and expected tokens.

### Semantic Errors

| Error Category | Example |
|:---|:---|
| Undeclared Identifier | Using an undefined variable |
| Duplicate Declaration | Declaring the same variable twice in one scope |
| Undeclared Table | Referencing a table before loading it |
| Invalid Column | Referencing a nonexistent column |
| Arithmetic Type Error | `"Hello" * 5` |
| Assignment Type Error | Assigning text to a number variable |
| Comparison Type Error | Comparing a number with text |
| Function Type Error | Applying mean to a text column |

### Execution Errors

Execution errors occur when a valid program encounters a problem during execution, such as a missing uploaded CSV file.

<br>

## 09 — Graphical User Interface

The Streamlit interface integrates all three compiler phases into a single application.

### Interface Components

- Source code editor.
- Sample program selector.
- CSV file uploader.
- Compiler execution button.
- Total token counter.
- Compilation status.
- Execution results.

### Result Tabs

| Tab | Description |
|:---|:---|
| **Tokens** | Token type, lexeme, and line number |
| **Symbol Table** | Lexical and semantic symbol information |
| **Parse** | Parsing trace and parse tree |
| **Problems** | Compiler and execution errors |
| **Python Code** | Generated Python code and execution results |

<br>

## 10 — Technology Stack

| Technology | Role |
|:---|:---|
| **Python** | Core compiler implementation |
| **Regular Expressions** | Lexical pattern recognition |
| **SLR(1)** | Syntax analysis |
| **Streamlit** | Interactive user interface |
| **Pandas** | Data processing and CSV operations |
| **OpenPyXL** | Excel parsing table processing |
| **Matplotlib** | Data visualization |
| **Git & GitHub** | Version control and repository management |

<br>

## 11 — Getting Started

### Prerequisites

Make sure Python and Git are installed on your machine.

### Step 1 — Clone the Repository

```bash
git clone https://github.com/ghadhalomar-arch/Sift-Compiler.git
cd Sift-Compiler
```

### Step 2 — Install Dependencies

```bash
python -m pip install streamlit pandas openpyxl matplotlib
```

### Step 3 — Launch the Complete Compiler

```bash
cd My_Sift_Code
python -m streamlit run app.py
```

### Step 4 — Run a Sift Program

1. Write a Sift program or select a predefined sample.
2. Upload the required CSV file if the program uses a load statement.
3. Run the compiler.
4. Inspect the tokens and symbol tables.
5. Review the parsing trace and parse tree.
6. Check the Problems tab for errors.
7. View the generated Python code and execution results.

### Optional — Run the Original Version

From the repository root:

```bash
python -m streamlit run app.py
```

### Optional — Regenerate the Original Parsing Table

```bash
python convert_table.py
```

The original parsing table is already available in `parsing_table.py`.

<br>

## 12 — Testing and Results

### Phase 01 — Lexical Analysis

| Test Case | Expected Result |
|:---|:---|
| Valid keywords and identifiers | Accepted |
| Valid numeric and text literals | Accepted |
| Valid operators and delimiters | Accepted |
| Invalid numeric format | Lexical Error |
| Invalid identifier length | Lexical Error |

### Phase 02 — Syntax Analysis

| Test Case | Expected Result |
|:---|:---|
| Arithmetic expressions | Accepted |
| Filtering and sorting | Accepted |
| Conditional statements | Accepted |
| Missing expression | Syntax Error |
| Missing end | Syntax Error |

### Phase 03 — Semantic Analysis and Execution

#### Test Case 01 — Valid Arithmetic and Assignment

```text
analysis Test
let x = 10
let y = (x + 5) * 2
x = 20
show y
end
```

**Result:** Compilation and execution successful.

**Expected Output:** 30

#### Test Case 02 — Valid Text Concatenation

```text
analysis Test
let x = "Hello"
let y = x + " World"
show y
end
```

**Result:** Compilation and execution successful.

**Expected Output:** Hello World

#### Test Case 03 — Invalid Arithmetic

```text
analysis Test
let x = "Hello" * 5
end
```

**Result:** Compiler stopped at Semantic Analyzer.

#### Test Case 04 — Invalid Assignment

```text
analysis Test
let x = 10
x = "Hello"
end
```

**Result:** Compiler stopped at Semantic Analyzer.

#### Test Case 05 — Invalid Comparison

```text
analysis Test
let x = 10
if x > "Hello" then
    show x
done
end
```

**Result:**

```text
Line 3: Type Error
```

#### Test Case 06 — Valid Built-in Functions

```text
analysis Test
load students from "students.csv" with (name text, score number, hours number)
let total = count(students)
let average = mean(students.score)
show total
show average
end
```

Sample CSV data:

```csv
name,score,hours
Amal,85,12
Badr,42,3
Dana,73,9
Fahad,58,6
Huda,91,14
Khalid,66,8
Lina,77,10
Omar,39,2
```

Generated Python code:

```python
students = read_csv('students.csv', usecols=['name', 'score', 'hours'])
total = len(students)
average = students['score'].mean()
show(total)
show(average)
```

**Execution Results:**

```text
8
66.375
```

**Result:** Compilation and execution successful.

#### Test Case 07 — Invalid Function Argument

```text
analysis Test
load students from "students.csv" with (name text, score number, hours number)
let average = mean(students.name)
show average
end
```

**Result:** Compiler stopped at Semantic Analyzer.

### Semantic Testing Summary

| Test Case | Category | Observed Result | Status |
|:---|:---:|:---|:---:|
| Arithmetic and Assignment | Valid | Successful Execution | Pass |
| Text Concatenation | Valid | Successful Execution | Pass |
| Invalid Arithmetic | Invalid | Semantic Error | Pass |
| Invalid Assignment | Invalid | Semantic Error | Pass |
| Invalid Comparison | Invalid | Type Error | Pass |
| Built-in Functions | Valid | Successful Execution | Pass |
| Invalid Function Argument | Invalid | Semantic Error | Pass |

The tested programs demonstrate successful compilation and execution of valid inputs and rejection of incompatible data types during semantic analysis.

<br>

## 13 — Project Structure

```text
Sift-Compiler/
│
├── scanner.py
├── parser.py
├── parsing_table.py
├── convert_table.py
├── Sift_SLR_Table.xlsx
├── app.py
│
├── My_Sift_Code/
│   ├── scanner.py
│   ├── parser.py
│   ├── parse_tree.py
│   ├── semantic.py
│   ├── symbol_table.py
│   ├── code_generator.py
│   └── app.py
│
└── README.md
```

### Main Components

| File | Responsibility |
|:---|:---|
| `scanner.py` | Lexical analysis and token generation |
| `parser.py` | SLR parsing and syntax validation |
| `parse_tree.py` | Parse tree representation |
| `semantic.py` | Semantic analysis and type checking |
| `symbol_table.py` | Scope and symbol table management |
| `code_generator.py` | Python code generation |
| `app.py` | Streamlit interface and compiler integration |

The complete compiler version is located inside `My_Sift_Code`.

<br>

## 14 — Development Roadmap

| Phase | Scope | Progress |
|:---|:---|:---:|
| **01** | Lexical Analysis | Completed |
| **02** | Syntax Analysis — SLR(1) Parser | Completed |
| **03** | Semantic Analysis and Code Generation | Implemented |

<br>

## 15 — Academic Information

| | |
|:---|:---|
| **Project** | Sift — A Simple Language for Data Scientists |
| **Course** | CS1313 — Compilers |
| **University** | Imam Mohammad Ibn Saud Islamic University |
| **College** | Computer and Information Sciences |
| **Department** | Computer Science |
| **Programming Language** | Python |
| **Parser Type** | SLR(1) |
| **Interface** | Streamlit |
| **Project Phases** | 3 |

<br>

---

<div align="center">

### SIFT COMPILER

**Phase 01 — Lexical Analysis**

**Phase 02 — Syntax Analysis**

**Phase 03 — Semantic Analysis & Code Generation**

*From Source Code to Execution.*

Computer Science · Compiler Design

Imam Mohammad Ibn Saud Islamic University

<br>

![Project Status](https://img.shields.io/badge/PROJECT-THREE_PHASES_IMPLEMENTED-2E8B57?style=for-the-badge)

</div>
