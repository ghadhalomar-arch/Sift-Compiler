from scanner import scan
from openpyxl import load_workbook
from parse_tree import TreeNode, print_tree

# Function to convert a token into its corresponding representation based on its type and lexeme.
def convert_token(token):
    token_type = token["Type"]
    lexeme = token["Lexeme"]

    if token_type == "IDENTIFIER":
        return "ID"

    elif token_type == "NUMBER":
        return "NUMLIT"

    elif token_type == "TEXT":
        return "STRLIT"

    elif token_type == "KEYWORD":
        if lexeme.lower() == "number":
            return "NUMBER_T"
        elif lexeme.lower() == "text":
            return "TEXT_T"

        return lexeme.upper()

    elif token_type == "OPERATOR":
        if lexeme == "=":
            return "ASSIGN"
        elif lexeme in ("==", "!=", "<", ">", "<=", ">="):
            return "RELOP"

    return lexeme


# Function to retrieve the action from the SLR table based on the current state and lookahead token.
def get_action(table, state, lookahead):
    headers = [cell.value for cell in table[1]]

    if lookahead not in headers:
        return None

    column = headers.index(lookahead) + 1
    row = state + 2

    action = table.cell(row=row, column=column).value

    return action


# Function to get the expected tokens from the ACTION table.
def get_expected_tokens(table, state):
    headers = [cell.value for cell in table[1]]

    # Only check terminal columns (ACTION section)
    goto_column = headers.index("col")
    terminals = headers[1:goto_column]

    expected = []

    for token in terminals:
        action = get_action(table, state, token)

        if action is not None and str(action).strip() not in ("", "—", "-", "–"):
            expected.append(token)

    return expected


# Function to display the parsing trace as a table.
def print_trace(trace):
    print("\nParsing Trace Table:")

    print(f"{'Step':<6} {'Stack':<35} {'Remaining Input':<65} Action")
    print("-" * 120)

    for row in trace:
        stack_text = str(row["Stack"])
        input_text = " ".join(row["Remaining Input"])
        action = row["Action"] if row["Action"] else "ERROR"

        print(f"{row['Step']:<6} {stack_text:<35} {input_text:<65} {action}")

# Function to parse the source code using the SLR parsing technique.
def parse(source, table, details=None):
    tokens, symbols, errors = scan(source)

    # Check if there are any errors returned from the scanner.
    if errors:
        for error in errors:
            print(error)
        return False

    # Convert scanner tokens into parser tokens
    parser_tokens = []

    for token in tokens:
        parser_tokens.append(convert_token(token))

    parser_tokens.append("$")


    # Initialize the parser stack
    stack = [0]
    # Store nodes for the parse tree
    node_stack = []

    # Position of the current input token
    input_index = 0

    # Grammar productions: rule number -> (left side, right side length)
    productions = {
        1: ("program", 4),
        2: ("stmts", 2),
        3: ("stmts", 0),
        4: ("stmt", 8),
        5: ("stmt", 4),
        6: ("stmt", 3),
        7: ("stmt", 4),
        8: ("stmt", 5),
        9: ("stmt", 2),
        10: ("stmt", 6),
        11: ("stmt", 5),
        12: ("stmt", 7),
        13: ("cols", 3),
        14: ("cols", 1),
        15: ("col", 2),
        16: ("type", 1),
        17: ("type", 1),
        18: ("order", 1),
        19: ("order", 1),
        20: ("kind", 1),
        21: ("kind", 1),
        22: ("cond", 3),
        23: ("expr", 3),
        24: ("expr", 3),
        25: ("expr", 1),
        26: ("term", 3),
        27: ("term", 3),
        28: ("term", 1),
        29: ("factor", 1),
        30: ("factor", 1),
        31: ("factor", 1),
        32: ("factor", 6),
        33: ("factor", 4),
        34: ("factor", 3)
    }

    #Store the parsing steps
    trace = []

    #Continue parsing until Accept or an Error is found
    while True:
        current_state = stack[-1]
        lookahead = parser_tokens[input_index]

        action = get_action(table, current_state, lookahead)

        #Record the current parsing step
        trace.append({
            "Step": len(trace) + 1,
            "Stack": stack.copy(),
            "Remaining Input": parser_tokens[input_index:].copy(),
            "Action": action
        })

        #Shift operation
        if action and str(action).startswith("s"):
            next_state = int(action[1:])

             #Create a terminal node
            node_stack.append(
                TreeNode(
                    f"{lookahead} ({tokens[input_index]['Lexeme']})",
                    lexeme=tokens[input_index]["Lexeme"],
                    line=tokens[input_index]["Line"]
                 )
            )

            stack.append(next_state)
            input_index += 1

        #Reduce operation
        elif action and str(action).startswith("r"):
            rule_number = int(action[1:])

            left_side, right_length = productions[rule_number] 
            
            #Get the children for the new node
            children = []

            for i in range(right_length):
                children.insert(0, node_stack.pop())

            if right_length == 0:
                children.append(TreeNode("ε"))

            # Create a nonterminal node
            node_stack.append(TreeNode(left_side, children))

            # Remove states according to the production length
            for i in range(right_length):
                stack.pop()

            # Find the GOTO state
            goto_state = get_action(table, stack[-1], left_side)

            stack.append(int(goto_state))

        # Accept operation
        elif action == "acc":
            print_trace(trace)

            print("\nParsing successful!")

            print("\nParse Tree:")
            print_tree(node_stack[-1])

            if details is not None:
                details["trace"] = trace
                details["tree"] = node_stack[-1]

            return True

        # Syntax error
        else:
            # Get the line number and unexpected token
            if input_index < len(tokens):
                error_token = tokens[input_index]
                line_number = error_token["Line"]
                found = error_token["Lexeme"]

            else:
                line_number = tokens[-1]["Line"] if tokens else 1
                found = "end of input"

            # Get the expected tokens from the ACTION table
            expected = get_expected_tokens(table, current_state)

            print(f"\nSyntax error at line {line_number}")
            print("Unexpected token:", found)
            print("Expected tokens:", ", ".join(expected))
            print_trace(trace)

            if details is not None:
                details["trace"] = trace
                details["error"] = (
                    f"Syntax error at line {line_number}\n"
                    f"Unexpected token: {found}\n"
                    f"Expected tokens: {', '.join(expected)}"
                )
            return False


# Test the parser
if __name__ == "__main__":
    source = """analysis Test
let x = 10
show x
end"""

    # Load the SLR table from the Excel file
    workbook = load_workbook("Sift_SLR_Table.xlsx")
    table = workbook["Full SLR Table"]

    # Parse the source code
    parse(source, table)
