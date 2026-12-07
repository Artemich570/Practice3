import unittest
from src.lexer import tokenize
from src.parser import Parser
from src.xml_gen import to_xml_string


def translate(text):
    """Вспомогательная функция трансляции строки в словарь."""
    return Parser(tokenize(text)).parse_program()


class TestConfigLanguage(unittest.TestCase):
    """Набор тестов для всех конструкций языка."""

    def test_numbers(self):
        """Проверка целых, дробных, отрицательных и научных чисел."""
        src = "a = 42 b = -3.14 c = .5 d = 2. e = 1.5e-2"
        res = translate(src)
        self.assertEqual(res["a"], 42)
        self.assertEqual(res["b"], -3.14)
        self.assertEqual(res["c"], 0.5)
        self.assertEqual(res["d"], 2.0)
        self.assertEqual(res["e"], 0.015)

    def test_nested_arrays(self):
        """Проверка простых и вложенных массивов."""
        src = "arr = { 1, { 2, 3 }, { } }"
        res = translate(src)
        self.assertEqual(res["arr"], [1, [2, 3], []])

    def test_const_expressions(self):
        """Проверка сложения, вычитания, pow() и ссылок на константы."""
        src = (
            "base = 2\n"
            "step = |base + 3|\n"
            "diff = |step - 1|\n"
            "power = |pow(base, diff) + 1|\n"
        )
        res = translate(src)
        self.assertEqual(res["step"], 5)
        self.assertEqual(res["diff"], 4)
        self.assertEqual(res["power"], 17)

    def test_nested_expr_in_array(self):
        """Проверка константных выражений внутри вложенных массивов."""
        src = "x = 10 matrix = { |x + 5|, { |pow(2, 3)|, |x - 2| } }"
        res = translate(src)
        self.assertEqual(res["matrix"], [15, [8, 8]])

    def test_xml_output(self):
        """Проверка генерации корректного XML."""
        res = translate("port = 8080")
        xml_str = to_xml_string(res)
        self.assertIn('<port type="number">8080</port>', xml_str)

    def test_syntax_errors(self):
        """Проверка обнаружения синтаксических ошибок."""
        with self.assertRaises(SyntaxError):
            translate("123 = 5")
        with self.assertRaises(SyntaxError):
            translate("x = |unknown + 1|")
        with self.assertRaises(SyntaxError):
            translate("x = { 1, 2 ")


if __name__ == "__main__":
    unittest.main()
