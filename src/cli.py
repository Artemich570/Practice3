import argparse
import sys
from src.lexer import tokenize
from src.parser import Parser
from src.xml_gen import to_xml_string


def parse_args(argv=None):
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Транслятор учебного конфигурационного языка в XML."
    )
    parser.add_argument("-i", "--input", required=True, help="Входной файл")
    parser.add_argument("-o", "--output", required=True, help="Выходной XML")
    return parser.parse_args(argv)


def main(argv=None):
    """Выполняет чтение, трансляцию и запись результата."""
    args = parse_args(argv)
    try:
        with open(args.input, "r", encoding="utf-8") as f_in:
            source = f_in.read()
        tokens = tokenize(source)
        constants = Parser(tokens).parse_program()
        xml_text = to_xml_string(constants)

        with open(args.output, "w", encoding="utf-8") as f_out:
            f_out.write(xml_text + "\n")
            
    except (OSError, SyntaxError, TypeError) as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()