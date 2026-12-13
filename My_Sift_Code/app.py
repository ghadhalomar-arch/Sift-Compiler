import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import symbol_table

from scanner import scan
from parser import parse
from semantic import analyze
from code_generator import generate_code, _sift_text, _sift_mask
from openpyxl import load_workbook
from contextlib import redirect_stdout
from io import StringIO, BytesIO
from parse_tree import print_tree


# Sample Sift programs
SAMPLES = {
    "Grades": '''analysis Grades
load students from "students.csv" with (name text, score number, hours number)
let total = count(students)
keep students where score >= 60
show total
end''',

    "Sales - Sorting and Filtering": '''analysis Sales
load sales from "sales.csv" with (city text, amount number)
let limit = 100
keep sales where amount >= limit
sort sales by amount desc
show sales
end''',

    "Count Students": '''analysis StudentCount
load students from "students.csv" with (name text, score number, hours number)
let total = count(students)
show total
end''',

    "Filter and Sort Students": '''analysis PassingStudents
load students from "students.csv" with (name text, score number, hours number)
keep students where score >= 60
sort students by score desc
show students
end''',

    "Student Average": '''analysis StudentAverage
load grades from "grades.csv" with (name text, score number)
let student = "Amal"
keep grades where name == student
let total = sum(grades.score)
let countGrades = count(grades)
let average = total / countGrades
show average
end''',

    "Lexical Error Examples": '''analysis Errors
let result = 12abc
let aVeryLongIdentifierName = 5
show "missing quote
show @
end'''
}

# Execute generated Python code
def execute_code(python_code, uploaded_files):

    outputs = []
    errors = []

    # Read an uploaded CSV file
    def read_csv(filename, **kwargs):
        for file in uploaded_files:
            if file.name == filename:
                return pd.read_csv(
                    BytesIO(file.getvalue()), **kwargs
                )

        raise FileNotFoundError(
            f"CSV file '{filename}' was not uploaded."
        )

    # Store values and tables
    def show(value):
        if isinstance(value, pd.DataFrame):
            outputs.append(("table", value.head(10).copy()))
        else:
            outputs.append(("value", value))

    # Create and store charts
    def plot(kind, table, y, x):
        fig, ax = plt.subplots()

        try:
            if kind == "bar":
                ax.bar(table[x], table[y])
            elif kind == "line":
                ax.plot(table[x], table[y])

            ax.set_xlabel(x)
            ax.set_ylabel(y)
            ax.set_title(f"{y} by {x}")

            outputs.append(("chart", fig))

        finally:
            plt.close(fig)

    # Functions available to generated Python code
    environment = {
        "read_csv": read_csv,
        "show": show,
        "plot": plot,
        "_sift_text": _sift_text,
        "_sift_mask": _sift_mask
    }

    try:
        exec(python_code, environment)

    except FileNotFoundError as error:
        errors.append(str(error))

    except ValueError as error:
        errors.append(f"Invalid data or missing column: {error}")

    except KeyError as error:
        errors.append(f"Column not found: {error}")

    except Exception as error:
        errors.append(f"Runtime error: {error}")

    return outputs, errors


# Run the compiler
def compile_program(source, uploaded_files):

    result = {
        "source": source,
        "tokens": [],
        "symbols": {},
        "semantic_symbols": [],
        "details": {},
        "errors": [],
        "python_code": None,
        "outputs": [],
        "stage": "Scanner"
    }

    try:

        # Phase 1: Lexical Analysis
        tokens, symbols, errors = scan(source)

        result["tokens"] = tokens
        result["symbols"] = symbols

        if errors:
            result["errors"] = list(errors)
            return result

        # Phase 2: Syntax Analysis
        result["stage"] = "Parser"

        workbook = load_workbook("Sift_SLR_Table.xlsx")
        table = workbook["Full SLR Table"]

        details = {}

        try:
            with redirect_stdout(StringIO()):
                success = parse(source, table, details)
        finally:
            workbook.close()

        result["details"] = details

        if not success:
            result["errors"] = [
                details.get("error", "Syntax error")
            ]
            return result

        # Phase 3: Semantic Analysis
        result["stage"] = "Semantic Analyzer"

        errors = analyze(details["tree"])

        # Collect semantic symbol table entries
        for scope in symbol_table.scopes:
            for symbol in scope.values():
                result["semantic_symbols"].append(symbol.copy())

        for columns in symbol_table.tables.values():
            for column in columns.values():
                result["semantic_symbols"].append(column.copy())

        if errors:
            result["errors"] = list(errors)
            return result

        # Code Generation
        result["stage"] = "Code Generator"

        result["python_code"] = generate_code(details["tree"])

        # Python Execution
        result["stage"] = "Execution"

        outputs, errors = execute_code(
            result["python_code"], uploaded_files
        )

        result["outputs"] = outputs
        result["errors"] = errors

        if not errors:
            result["stage"] = "Completed"

    except Exception as error:
        result["errors"].append(str(error))

    return result


# Load a sample program
def load_sample():
    st.session_state["sift_source"] = SAMPLES[
        st.session_state["sample_choice"]
    ]
    st.session_state["scan_result"] = None


# Clear results when uploaded files change
def clear_results():
    st.session_state["scan_result"] = None


# GUI
st.set_page_config(
    page_title="Sift Compiler",
    layout="wide"
)

st.title("Sift Compiler")
st.subheader("Lexical, Syntax and Semantic Analysis")


# Initialize session state
if "sift_source" not in st.session_state:
    st.session_state["sift_source"] = ""

if "scan_result" not in st.session_state:
    st.session_state["scan_result"] = None


# Sample selection
st.selectbox(
    "Sample program",
    list(SAMPLES),
    index=None,
    placeholder="Select a sample program",
    key="sample_choice"
)

st.button(
    "Load Sample",
    on_click=load_sample,
    disabled=st.session_state.get("sample_choice") is None
)


# Code editor
source = st.text_area(
    "Sift Code Editor",
    key="sift_source",
    height=250
)


# CSV uploader
uploaded_files = st.file_uploader(
    "Upload CSV Files",
    type=["csv"],
    accept_multiple_files=True,
    on_change=clear_results
)


# Run Compiler button
if st.button("Run Compiler"):

    if not source.strip():
        st.session_state["scan_result"] = None
        st.warning("Enter a Sift program first.")

    else:
        st.session_state["scan_result"] = compile_program(
            source, uploaded_files
        )


# Display compiler results
result = st.session_state["scan_result"]

if result is not None:

    if source != result["source"]:
        st.info("The editor has changed. Run the compiler again.")

    elif result["stage"] == "Completed":
        st.success("Compilation and execution successful!")

    else:
        st.error(f'Compiler stopped at: {result["stage"]}')

    st.metric("Total Tokens", len(result["tokens"]))

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Tokens",
        "Symbol Table",
        "Parse",
        "Problems",
        "Python Code"
    ])


    # Tokens tab
    with tab1:

        st.dataframe(
            pd.DataFrame(
                result["tokens"],
                columns=["Type", "Line", "Lexeme"]
            )
        )


    # Symbol Table tab
    with tab2:

        st.subheader("Lexical Symbol Table")

        rows = []

        for name, line in result["symbols"].items():
            rows.append({
                "Identifier": name,
                "First Line": line
            })

        st.dataframe(
            pd.DataFrame(
                rows,
                columns=["Identifier", "First Line"]
            )
        )

        st.subheader("Semantic Symbol Table")

        st.dataframe(
            pd.DataFrame(
                result["semantic_symbols"],
                columns=["name", "kind", "type", "scope", "line"]
            )
        )


    # Parse tab
    with tab3:

        details = result["details"]

        if details:

            st.subheader("Parsing Trace")

            rows = []

            for step in details.get("trace", []):
                rows.append({
                    "Step": step["Step"],
                    "Stack": str(step["Stack"]),
                    "Remaining Input": " ".join(
                        step["Remaining Input"]
                    ),
                    "Action": step["Action"]
                })

            if rows:
                st.table(pd.DataFrame(rows))

            if details.get("tree") is not None:

                st.subheader("Parse Tree")

                tree_output = StringIO()

                with redirect_stdout(tree_output):
                    print_tree(details["tree"])

                st.code(tree_output.getvalue())

        else:
            st.info("No parsing results available.")


    # Problems tab
    with tab4:

        if result["errors"]:

            st.subheader(result["stage"] + " Errors")

            for error in result["errors"]:
                st.error(str(error))

        else:
            st.success("No problems found.")


    # Python Code tab
    with tab5:

        if result["python_code"] is not None:
            st.code(
                result["python_code"],
                language="python"
            )

        else:
            st.info("Python code has not been generated.")


    # Execution Results
    st.divider()
    st.subheader("Execution Results")

    if source != result["source"]:
        st.info("Run the compiler again to update the results.")

    elif result["stage"] in ["Execution", "Completed"]:

        for output_type, value in result["outputs"]:

            if output_type == "table":
                st.dataframe(value)

            elif output_type == "chart":
                st.pyplot(value)

            else:
                st.write(value)

        if result["errors"]:
            st.error("Execution failed. See the Problems tab.")

        else:
            st.success("Program executed successfully!")

    else:
        st.info("Execution requires successful compilation.")