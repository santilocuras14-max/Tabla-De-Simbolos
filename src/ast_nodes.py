class Node:
    """Clase base para todos los nodos del AST."""
    pass


class Assign(Node):
    def __init__(self, target, expr):
        self.target = target  # string, nombre del identificador
        self.expr = expr      # Node

    def __repr__(self):
        return f"Assign(target={self.target!r}, expr={self.expr!r})"


class BinOp(Node):
    def __init__(self, op, left, right):
        self.op = op          # '+', '-', '*', '/'
        self.left = left      # Node
        self.right = right    # Node

    def __repr__(self):
        return f"BinOp(op={self.op!r}, left={self.left!r}, right={self.right!r})"


class Id(Node):
    def __init__(self, name):
        self.name = name      # string

    def __repr__(self):
        return f"Id(name={self.name!r})"


class Num(Node):
    def __init__(self, value):
        self.value = value    # string o int

    def __repr__(self):
        return f"Num(value={self.value!r})"
