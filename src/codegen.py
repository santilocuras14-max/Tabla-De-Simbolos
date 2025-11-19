from .ast_nodes import Assign, BinOp, Id, Num

_temp_count = 0


def reset_temps():
    """Reinicia el contador de temporales (útil para pruebas)."""
    global _temp_count
    _temp_count = 0


def newtemp():
    """Genera un nuevo nombre de temporal (t1, t2, ...)."""
    global _temp_count
    _temp_count += 1
    return f"t{_temp_count}"


def gen_code(node):
    """Genera código de tres direcciones (TAC) a partir de un AST.

    Retorna:
        place (str): nombre de la variable/temporal donde queda el resultado.
        code  (list[tuple]): lista de instrucciones TAC de la forma
            (op, arg1, arg2, result)
    """
    if isinstance(node, Id):
        # El valor ya está en la variable
        return node.name, []

    if isinstance(node, Num):
        # Usamos directamente el literal
        return str(node.value), []

    if isinstance(node, BinOp):
        left_place, left_code = gen_code(node.left)
        right_place, right_code = gen_code(node.right)
        result = newtemp()
        code = []
        code.extend(left_code)
        code.extend(right_code)
        code.append((node.op, left_place, right_place, result))
        return result, code

    if isinstance(node, Assign):
        expr_place, expr_code = gen_code(node.expr)
        code = []
        code.extend(expr_code)
        # Instrucción de asignación: target = expr_place
        code.append(("=", expr_place, "", node.target))
        return node.target, code

    raise ValueError(f"Nodo AST no soportado: {type(node)}")
