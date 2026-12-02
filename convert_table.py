import  openpyxl 

book = openpyxl.load_workbook("Sift_SLR_Table.xlsx")
sheet = book["Full SLR Table"]
table = list(sheet.values)
headers = table[0]
ACTION = {}
GOTO  = {}
for row in table[1:]:
    state = row [0]
    ACTION[state] = {}
    GOTO [state] = {}

    for i in range(1, len(headers)):
        value = str(row[i])
        if row [i] not in (None,"","-","-"):
            if i <= headers.index("$"):
                if value.startswith(("s","r")) or value == "acc":
                 ACTION[state][headers[i]]= row[i]
            else:
                if value.isdigit():
                 GOTO[state][headers[i]]= row[i]

file = open("parsing_table.py","w")
file.write("ACTION = {\n")
for state in ACTION :
    file.write(f"       {state} : {ACTION[state]} , \n")
file.write("}\n")

file.write("GOTO = {\n")
for state in GOTO :
    file.write(f"       {state} : {GOTO[state]} , \n")
file.write("}\n")

file.close()
print("done")