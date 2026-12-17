import symbol_table as st

# determine the data type of an a expression
def get_type(node, table=None):
    # num check
    if node.symbol.startswith("NUMLIT "):
        return "number"
    # text chack
    if node.symbol.startswith("STRLIT "):
        return "text"
    # retrive the id type from symbol table 
    if node.symbol.startswith("ID "):

        if table is None :
            symbol = st.check_identifier(node.lexeme , node.line)
        else:
              symbol = st.lookup_keep(table,node.lexeme,node.line)

        if symbol is not None :
            return symbol["type"]
        return None
    children = node.children
    #check count function 
    if len (children)==4:
        if children[0].lexeme == "count":
              if st.check_table(children[2].lexeme , children[2].line):
                   return"number"
        st.errors.append(f"Line {children[0].line}: Invalid function")
        return None
    #check numeric function
    if len (children)==6 :
        function = children[0].lexeme
        if function in ["mean", "sum", "min", "max"]:
            column = st.check_column(children[2].lexeme,children[4].lexeme,children[4].line)
            if column is not None :
                if column["type"] == "number" :
                      return "number"
                st.errors.append ( f"Line {children[4].line}: Type Error")
        else:
            st.errors.append(f"Line {children[0].line}: Invalid function")
        return None

    # check the expressions with one child
    if len(children) == 1:
        return get_type(children[0],table)
    if len(children)==3:
         # check inside parentheses
        if children[0].lexeme == "(":
            return get_type(children[1],table)
        # determine types of both operands 
        left = get_type(children[0],table)
        right = get_type(children[2],table)

        operator = children[1].lexeme
        #check if both are num 
        if operator in ["+","-","*","/"]:
            if left is None or right is None:
                return None
            if left == "number" and right == "number":
                            return "number"
            
            # Allow text concatenation using the + operator
            if operator == "+":
                if left in ["number", "text"] and right in ["number", "text"]:
                    return "text"
            
            # report 
            st.errors.append(f"Line {children[1].line} : Type Error ")
    return None
            
            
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
#check the type used in comperison 
def check_condition(node , table=None):
    children = node.children
    left = get_type(children[0],table)
    right = get_type(children[2],table)
    operator = children[1].lexeme

    if left is not None and right is not None :
        if left != right or left not in ["number", "text"]::
              st.errors.append( f"Line {children[1].line}: Type Error")
        elif left=="text" and operator not in ["==","!="]:
             st.errors.append( f"Line {children[1].line}: Type Error")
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
        # determine the var type 
        data_type = get_type(children[3])
        # store the var and the type in the symbol table
        st.declare(
            children[1].lexeme,
            data_type,
            children[1].line
        )

    # KEEP statement
    elif command == "keep":
        table = children[1].lexeme

        if st.check_table(table, children[1].line):
            check_condition(children[3], table)

    # SORT statement
    elif command == "sort":
        st.check_column(
            children[1].lexeme,
            children[3].lexeme,
            children[3].line
        )

    # SHOW statement
    elif command == "show":
        get_type(children[1])

    # PLOT statement
    elif command == "plot":
        table = children[2].lexeme

        if st.check_table(table, children[2].line):
            column = st.check_column(table, children[3].lexeme,
                            children[3].line)

            st.check_column(table, children[5].lexeme,
                            children[5].line)
            #if y column type 
            if column is not None:
                 if column["type"]!="number":
                      st.errors.append( f"Line {children[3].line}: Plot requires a numeric column")
            
            

    # IF statement
    elif command == "if":
        check_condition(children[1])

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
            else :
                 new_type = get_type(children[2])

                 if new_type is not None :   
                      if symbol["type"] != new_type:
                        st.errors.append(
                            f"Line {line}: Type Error"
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

