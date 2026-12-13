
# Class representing a node in the parse tree
class TreeNode:
    def __init__(self, symbol, children=None, lexeme=None, line=None):
        self.symbol = symbol
        self.children = children if children is not None else []
        self.lexeme = lexeme
        self.line = line


# Function to print the parse tree with indentation
def print_tree(node, level=0):
    print("  " * level + node.symbol)

    for child in node.children:
        print_tree(child, level + 1)