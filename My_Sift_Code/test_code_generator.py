from parser import parse
from openpyxl import load_workbook
from code_generator import generate_code
import pandas as pd


source = """analysis Test
let name = "Sara"
let score = 95
show name
show score
show "Score: " + score
end"""

# Display a value or the first 10 rows of a table
def show(value):
    if isinstance(value, pd.DataFrame):
        print(value.head(10))
    else:
        print(value)

workbook = load_workbook("Sift_SLR_Table.xlsx")
table = workbook["Full SLR Table"]

details = {}

if parse(source, table, details):

    python_code = generate_code(details["tree"])

    print("\nGenerated Python Code:")
    print(python_code)
    print("\nExecution Result:")

    exec(python_code, {"show": show, "pd": pd})