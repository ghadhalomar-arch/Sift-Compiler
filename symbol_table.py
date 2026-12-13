
# Initialize the global scope
scopes = [{}]

# Store semantic errors
errors = []
tables = {}
# Enter a new block scope
def enter_scope():
    scopes.append({})

# Exit the current block scope
def exit_scope():
    if len(scopes) > 1:
        scopes.pop()


# Declare a new identifier
def declare(name, data_type, line, kind="variable"):
    if name in scopes[-1]:
        errors.append(f"Line {line}: {name} is already declared")
    else:
        if len(scopes) == 1:
            scope_name = "global"
        else:
            scope_name = "block"

        scopes[-1][name] = {
            "name": name,
            "kind": kind,
            "type": data_type,
            "scope": scope_name,
            "line": line
        }

# Declare a new table
def declare_table(name, line):
    if name in scopes[0]:
        errors.append(f"Line {line}: {name} is already declared")
    else:
        #scopes[0] refers to the global scope because tables belong to the global scope.
        scopes[0][name] = { 
            "name": name,
            "kind": "table",
            "type": "table",
            "scope": "global",
            "line": line
        }

        tables[name] = {}

# Declare a column inside a table
def declare_column(table, name, data_type, line):
    if table not in tables:
        errors.append(f"Line {line}: Table {table} is not declared")

    elif name in tables[table]:
        errors.append(f"Line {line}: Column {name} is already declared")

    else:
        tables[table][name] = {
            "name": name,
            "kind": "column",
            "type": data_type,
            "scope": table,
            "line": line
        }

# Search for an identifier
def lookup(name):
    for scope in reversed(scopes):
        if name in scope:
            return scope[name]

    return None

# Search for a column inside a table
def lookup_column(table, name):
    if table in tables:
        if name in tables[table]:
            return tables[table][name]

    return None

# Search columns before variables inside KEEP
def lookup_keep(table, name, line):
    if not check_table(table, line):
        return None

    column = lookup_column(table, name)

    if column is not None:
        return column

    return check_identifier(name, line)

# Check if an identifier is declared
def check_identifier(name, line):
    symbol = lookup(name)

    if symbol is None:
        errors.append(f"Line {line}: {name} is not declared")

    return symbol

# Check if a table is declared
def check_table(name, line):
    if name not in tables:
        errors.append(f"Line {line}: Table {name} is not declared")
        return False

    return True

# Check if a column exists in a table
def check_column(table, name, line):
    if not check_table(table, line):
        return None

    column = lookup_column(table, name)

    if column is None:
        errors.append(f"Line {line}: Column {name} does not exist in {table}")

    return column


# Reset before analyzing a new program
def reset():
    scopes.clear()
    scopes.append({})
    errors.clear()
    tables.clear()
