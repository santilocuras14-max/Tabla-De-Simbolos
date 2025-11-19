"""Punto de entrada del mini-compilador.

Por ahora, construimos un AST fijo para el programa:

    a = b + c * d;

y generamos su código en tres direcciones (TAC).
"""

from .ast_nodes import Assign, BinOp, Id
from .codegen import gen_code, reset_temps


def build_example_ast():
    """Construye el AST para: a = b + c * d;"""
    # a = b + c * d;
    return Assign(
        target="a",
        expr=BinOp(
            "+",
            Id("b"),
            BinOp("*", Id("c"), Id("d"))
        )
    )


def print_tac(code):
    """Imprime las instrucciones TAC en formato legible."""
    for op, arg1, arg2, res in code:
        if op == "=":
            print(f"{res} = {arg1}")
        else:
            print(f"{res} = {arg1} {op} {arg2}")


def main():
    reset_temps()
    ast = build_example_ast()
    _, code = gen_code(ast)
    print("Código de tres direcciones (TAC):")
    print("--------------------------------")
    print_tac(code)


if __name__ == "__main__":
    main()
