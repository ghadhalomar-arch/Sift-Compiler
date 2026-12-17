import numpy as np
import keyword

# Store generated Python code, tables and scopes
python_code = []
tables = {}
scopes = [{}]


# Add a line of Python code
def emit(code, indent=0):
    python_code.append("    " * indent + code)


# Clear previous generation data
def reset():
    python_code.clear()
    tables.clear()
    scopes.clear()
    scopes.append({})


# Avoid conflicts with Python keywords and helper names
def python_name(name):
    if keyword.iskeyword(name) or name in ("pd", "show", "plot", "len", "str", "read_csv"):
        return "_sift_" + name

    return name


# Search for an identifier
def lookup(name):
    for scope in reversed(scopes):
        if name in scope:
            return scope[name]

    return python_name(name), "table"


# Collect column names and types from a LOAD statement
def get_columns(node):
    if node.symbol == "col":
        return {
            node.children[0].lexeme:
            node.children[1].children[0].lexeme
        }

    columns = {}

    for child in node.children:
        columns.update(get_columns(child))

    return columns


# Translate expressions and return their types
def generate_expression(node, table=None):
    children = node.children

    if node.symbol == "factor":

        # Single value or identifier
        if len(children) == 1:
            child = children[0]
            value = child.lexeme

            # Text literal
            if child.symbol.startswith("STRLIT "):
                return repr(value[1:-1]), "text"

            # Number literal
            if child.symbol.startswith("NUMLIT "):
                if "." in value:
                    return str(float(value)), "number"
                else:
                    return str(int(value)), "number"

            # Column inside a KEEP statement
            if table is not None and value in tables[table]:
                return (
                    f"{python_name(table)}[{value!r}]",
                    tables[table][value]
                )

            return lookup(value)

        # COUNT function
        if len(children) == 4:
            name = python_name(children[2].lexeme)
            return f"len({name})", "number"

        # MEAN, SUM, MIN and MAX functions
        if len(children) == 6:
            function = children[0].lexeme
            name = python_name(children[2].lexeme)
            column = children[4].lexeme

            return f"{name}[{column!r}].{function}()", "number"

        # Expression inside parentheses
        code, data_type = generate_expression(children[1], table)

        return f"({code})", data_type

    # Expression with one child
    if len(children) == 1:
        return generate_expression(children[0], table)

    # Arithmetic expressions
    left, left_type = generate_expression(children[0], table)
    right, right_type = generate_expression(children[2], table)

    operator = children[1].lexeme

    # Text concatenation
    if operator == "+" and "text" in (left_type, right_type):

        if table is None:
            return f"(str({left}) + str({right}))", "text"

        return f"(_sift_text({left}) + _sift_text({right}))", "text"

    # Numeric operations
    return f"({left} {operator} {right})", "number"


# Translate comparison conditions
def generate_condition(node, table=None):
    left, _ = generate_expression(node.children[0], table)
    right, _ = generate_expression(node.children[2], table)

    operator = node.children[1].lexeme

    return f"{left} {operator} {right}"


# Generate a conditional block
def generate_block(node, indent):
    scopes.append({})

    before = len(python_code)

    generate_tree(node, indent)

    # Empty blocks require PASS in Python
    if len(python_code) == before:
        emit("pass", indent)

    scopes.pop()


# Translate each Sift statement
def generate_statement(node, indent):
    c = node.children
    command = c[0].lexeme

    # LOAD statement
    if command == "load":
        name = c[1].lexeme
        filename = c[3].lexeme[1:-1]

        columns = get_columns(c[6])

        tables[name] = columns
        scopes[0][name] = (python_name(name), "table")

        emit(f"{python_name(name)} = read_csv({filename!r}, usecols={list(columns)!r})", indent)
        

    # LET statement
    elif command == "let":
        name = c[1].lexeme

        code, data_type = generate_expression(c[3])

        target = python_name(name)

        # Give block variables separate Python names
        if len(scopes) > 1:
            target = f"_block_{len(scopes)}_{name}"

        scopes[-1][name] = (target, data_type)

        emit(f"{target} = {code}", indent)

    # KEEP statement
    elif command == "keep":
        name = c[1].lexeme
        target = python_name(name)

        condition = generate_condition(c[3], name)

        emit(
            f"{target} = {target}[_sift_mask({target}, {condition})]",
            indent
        )

    # SORT statement
    elif command == "sort":
        target = python_name(c[1].lexeme)
        column = c[3].lexeme

        ascending = c[4].children[0].lexeme == "asc"

        emit(
            f"{target} = {target}.sort_values({column!r}, ascending={ascending})",
            indent
        )

    # SHOW statement
    elif command == "show":
        code, _ = generate_expression(c[1])

        emit(f"show({code})", indent)

    # PLOT statement
    elif command == "plot":
        kind = c[1].children[0].lexeme
        target = python_name(c[2].lexeme)

        y = c[3].lexeme
        x = c[5].lexeme

        emit(
            f"plot({kind!r}, {target}, {y!r}, {x!r})",
            indent
        )

    # IF statement
    elif command == "if":
        condition = generate_condition(c[1])

        emit(f"if {condition}:", indent)

        generate_block(c[3], indent + 1)

        # OTHERWISE block
        if len(c) == 7:
            emit("else:", indent)

            generate_block(c[5], indent + 1)

    # Assignment statement
    else:
        target, _ = lookup(command)

        code, _ = generate_expression(c[2])

        emit(f"{target} = {code}", indent)


# Traverse the parse tree
def generate_tree(node, indent=0):
    if node.symbol == "stmt":
        generate_statement(node, indent)

    else:
        for child in node.children:
            generate_tree(child, indent)


# Main code generation function
def generate_code(tree):
    reset()

    generate_tree(tree)

    return "\n".join(python_code)


# Convert values or columns into text
def _sift_text(value):
    if hasattr(value, "astype"):
        return value.astype(str)

    return str(value)


# Handle filtering conditions
def _sift_mask(table, condition):
    if isinstance(condition, bool , np.bool_):
        return [condition] * len(table)

    return condition

