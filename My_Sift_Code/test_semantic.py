from parser import parse
from openpyxl import load_workbook
from semantic import analyze
import symbol_table as st

source = """analysis Test
load students from "students.csv" with (name text, score number)
students = 10
let X = 20
show x
show Y
end"""

workbook = load_workbook("Sift_SLR_Table.xlsx")
table = workbook["Full SLR Table"]

details = {}

if parse(source, table, details):

    errors = analyze(details["tree"])

    print("\nSemantic Symbol Table:")
    print(st.scopes)

    print("\nTable Columns:")
    print(st.tables)

    print("\nSemantic Errors:")

    for error in errors:
        print(error)