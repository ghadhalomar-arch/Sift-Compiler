import symbol_table as st

# Check identifiers used inside expressions
def check_expression(node, table=None):

    if node.symbol == "factor":
        children = node.children

        # A single identifier
        if len(children) == 1:
            child = children[0]

            if child.symbol.startswith("ID "):
                if table is None:
                    st.check_identifier(child.lexeme, child.line)
                else:
                    st.lookup_keep(table, child.lexeme, child.line)

            return

        # Function with a table argument
        if len(children) == 4:
            st.check_table(children[2].lexeme, children[2].line)
            return

        # Function with a table and column argument
        if len(children) == 6:
            st.check_column(
                children[2].lexeme,
                children[4].lexeme,
                children[4].line
            )
            return

    for child in node.children:
        check_expression(child, table)

# Process column declarations inside LOAD
def check_columns(node, table):

    if node.symbol == "col":
        name = node.children[0].lexeme
        data_type = node.children[1].children[0].lexeme
        line = node.children[0].line

        st.declare_column(table, name, data_type, line)

    else:
        for child in node.children:
            check_columns(child, table)

# Check each Sift statement
def check_statement(node):
    children = node.children
    command = children[0].lexeme

    # LOAD statement
    if command == "load":
        name = children[1].lexeme
        line = children[1].line

        if name in st.scopes[0]:
            st.declare_table(name, line)
        else:
            st.declare_table(name, line)
            check_columns(children[6], name)

    # LET statement
    elif command == "let":
        check_expression(children[3])

        st.declare(
            children[1].lexeme,
            None,
            children[1].line
        )

    # KEEP statement
    elif command == "keep":
        table = children[1].lexeme

        if st.check_table(table, children[1].line):
            check_expression(children[3], table)

    # SORT statement
    elif command == "sort":
        st.check_column(
            children[1].lexeme,
            children[3].lexeme,
            children[3].line
        )

    # SHOW statement
    elif command == "show":
        check_expression(children[1])

    # PLOT statement
    elif command == "plot":
        table = children[2].lexeme

        if st.check_table(table, children[2].line):
            st.check_column(table, children[3].lexeme,
                            children[3].line)

            st.check_column(table, children[5].lexeme,
                            children[5].line)

    # IF statement
    elif command == "if":
        check_expression(children[1])

        st.enter_scope()
        check_tree(children[3])
        st.exit_scope()

        # OTHERWISE block
        if len(children) == 7:
            st.enter_scope()
            check_tree(children[5])
            st.exit_scope()

        # Assignment statement
    else:
        name = children[0].lexeme
        line = children[0].line

        symbol = st.check_identifier(name, line)

        if symbol is not None:
            if symbol["kind"] != "variable":
                st.errors.append(
                    f"Line {line}: {name} is not a variable"
                )

        check_expression(children[2])

# Visit the nodes of the parse tree
def check_tree(node):

    if node.symbol == "stmt":
        check_statement(node)

    else:
        for child in node.children:
            check_tree(child)

# Start semantic analysis
def analyze(tree):
    st.reset()
    check_tree(tree)

    return st.errors

