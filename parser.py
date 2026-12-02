from scanner import scan
from parsing_table import ACTION , GOTO 

grammar = {
    0 : ("S'" , ["program"]),
    1 : ("program",["ANALYSIS" , "ID" , "stmts" , "END"]),
    2 : ("stmts",["stmts", "stmt"]),
    3 : ("stmts",[]),
    4 : ("stmt",["LOAD","ID","FROM","STRLIT","WITH","(","cols",")"]),
    5 : ("stmt",["LET","ID","ASSIGN","expr"]),
    6 : ("stmt",["ID","ASSIGN","expr"]),
    7 : ("stmt",["KEEP","ID","WHERE","cond"]),
    8 : ("stmt",["SORT","ID","BY","ID","order"]),
    9 : ("stmt",["SHOW","expr"]),
    10 : ("stmt",["PLOT","kind","ID","ID","BY","ID"]),
    11 : ("stmt",["IF","cond","THEN","stmts","DONE"]),
    12 : ("stmt",["IF","cond","THEN","stmts","OTHERWISE","stmts","DONE"]),
    13 : ("cols",["cols",",","col"]),
    14: ("cols",["col"]),
    15 : ("col",["ID","type"]),
    16 : ("type",["NUMBER_T"]),
    17 : ("type",["TEXT_T"]),
    18 : ("order",["ASC"]),
    19 : ("order",["DESC"]),
    20: ("kind",["BAR"]),
    21 : ("kind",["LINE"]),
    22 : ("cond",["expr","RELOP","expr"]),
    23 : ("expr",["expr","+","term"]),
    24 : ("expr",["expr","-","term"]),
    25 : ("expr",["term"]),
    26 : ("term",["term","*","factor"]),
    27 : ("term",["term","/","factor"]),
    28 : ("term",["factor"]),
    29 : ("factor",["NUMLIT"]),
    30 : ("factor",["STRLIT"]),
    31 : ("factor",["ID"]),
    32 : ("factor",["ID","(","ID",".","ID",")"]),
    33 : ("factor",["ID","(","ID",")"]),
    34 : ("factor",["(","expr",")"]),

}
def convert_tokens(tokens):
    result = []

    for token in tokens :
        kind = token["Type"]
        value = token["Lexeme"]

        if kind == "IDENTIFIER":
            result.append("ID")
        elif kind =="NUMBER":
            result.append("NUMLIT")
        elif kind == "TEXT":
            result.append("STRLIT")
        elif kind == "KEYWORD":
            if value == "number":
                result.append("NUMBER_T")
            elif value == "text":
                result.append("TEXT_T")
            else:
                result.append(value.upper())

        elif value == "=":
            result.append("ASSIGN")

        elif value in ["==", "!=", "<", ">", "<=", ">="]:
            result.append("RELOP")

        else:
            result.append(value)

    return result
def print_tree (node,level =0 ):
    name,children = node 
    print("  "*level+name)

    for child in children:
        print_tree(child,level+1)

def parser(tokens , lines ):
    tokens = tokens+["$"]
    stack =[0]
    i=0
    step = 1
    trace = []
    tree = []
    while True :
        state = stack[-1]
        token = tokens[i]

        action = ACTION[state].get(token)

        print(step,stack,tokens[i:],action)
        trace.append({
            "Step": step,
            "Stack": " ".join(map(str,stack)),
            "Input": " ".join(tokens[i:]),
            "Action": action
        })

        if action is None:
            print("Syntax Error")
            print("Line : ", lines[i])
            print("Found : ", token)
            print("Expected : ", list(ACTION[state].keys()))
            return False, trace, None, {
                "Line": lines[i],
                "Found": token,
                "Expected": list(ACTION[state].keys())
}
        elif action == "acc": 
            print("Parsing successful")
            print("parse tree :")
            print_tree(tree[0])
            return True, trace, tree[0], None
        elif action.startswith("s"):
            stack.append(token)
            stack.append(int(action[1:]))
            tree.append((token,[]))
            i+=1
        elif action.startswith("r"):
            rule = int(action[1:])
            left,right = grammar[rule]
            children = []
            for j in range (len(right)):
                children.insert(0,tree.pop())

            tree.append((left,children))
            for j in range(len(right)*2):
                stack.pop()
            state = stack[-1]
            stack.append(left)
            stack.append(GOTO[state][left])
        step += 1 


if __name__ == "__main__":
    source = """analysis test
let x = 5 + 3
end"""

    tokens, symbols, errors = scan(source)

    if errors:
        print(errors)
    else:
        lines = []

        for token in tokens:
            lines.append(token["Line"])

        lines.append(len(source.splitlines()))

        tokens = convert_tokens(tokens)
        parser(tokens, lines)