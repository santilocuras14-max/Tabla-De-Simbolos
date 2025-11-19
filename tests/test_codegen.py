import unittest

from src.ast_nodes import Assign, BinOp, Id
from src.codegen import gen_code, reset_temps


class TestCodegen(unittest.TestCase):
    def test_simple_assignment(self):
        # Programa: a = b + c * d;
        ast = Assign(
            target="a",
            expr=BinOp(
                "+",
                Id("b"),
                BinOp("*", Id("c"), Id("d"))
            )
        )

        reset_temps()
        place, code = gen_code(ast)

        self.assertEqual(place, "a")
        # Esperamos:
        # t1 = c * d
        # t2 = b + t1
        # a  = t2
        expected = [
            ("*", "c", "d", "t1"),
            ("+", "b", "t1", "t2"),
            ("=", "t2", "", "a"),
        ]
        self.assertEqual(code, expected)


if __name__ == "__main__":
    unittest.main()
