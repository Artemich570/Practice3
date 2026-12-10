class Parser:
    """Парсер конфигурационного языка с вычислением выражений."""

    def __init__(self, tokens):
        """Инициализирует парсер списком токенов."""
        self.tokens = tokens
        self.pos = 0
        self.constants = {}

    def current(self):
        """Возвращает текущий токен."""
        return self.tokens[self.pos]
    
    def eat(self, expected_kind):
        """Потребляет токен заданного типа или вызывает ошибку."""
        kind, value = self.current()
        if kind != expected_kind:
            raise SyntaxError(
                f"Ожидался токен {expected_kind}, получен {kind}"
            )
        self.pos += 1
        return value

    def parse_program(self):
        """Разбирает программу и возвращает словарь констант."""
        while self.current()[0] != "EOF":
            name = self.eat("NAME")
            self.eat("ASSIGN")
            self.constants[name] = self.parse_value()
        return self.constants

    def parse_value(self):
        """Разбирает значение: число, массив или выражение."""
        kind, _ = self.current()
        if kind == "NUMBER":
            raw = self.eat("NUMBER")
            return float(raw) if ("." in raw or "e" in raw.lower()) \
                else int(raw)
        if kind == "LBRACE":
            return self.parse_array()
        if kind == "PIPE":
            return self.parse_const_expr()
        
        raise SyntaxError(f"Неожиданный токен при разборе значения: {kind}")

    def parse_array(self):
        """Разбирает массив вида { v1, v2, ... }."""
        self.eat("LBRACE")
        items = []
        if self.current()[0] != "RBRACE":
            items.append(self.parse_value())
            while self.current()[0] == "COMMA":
                self.eat("COMMA")
                items.append(self.parse_value())

        self.eat("RBRACE")
        return items

    def parse_const_expr(self):
        """Разбирает константное выражение в вертикальных чертах."""
        self.eat("PIPE")
        result = self.parse_add_sub()
        self.eat("PIPE")
        return result

    def parse_add_sub(self):
        """Вычисляет операции сложения и вычитания."""
        left = self.parse_atom()
        while self.current()[0] in ("PLUS", "MINUS"):
            op = self.eat(self.current()[0])
            right = self.parse_atom()
            left = left + right if op == "+" else left - right

        return left

    def parse_atom(self):
        """Вычисляет базовый элемент выражения: число, имя или pow()."""
        kind, _ = self.current()
        if kind == "NUMBER":
            return self.parse_value()
        
        if kind == "NAME":
            name = self.eat("NAME")
            if name not in self.constants:
                raise SyntaxError(f"Неизвестная константа: {name}")
            return self.constants[name]
        
        if kind == "POW":
            return self.parse_pow()
        
        raise SyntaxError(f"Ошибка в выражении на токене: {kind}")

    def parse_pow(self):
        """Вычисляет функцию pow(основание, степень)."""
        self.eat("POW")
        self.eat("LPAREN")
        base = self.parse_add_sub()
        self.eat("COMMA")
        exp = self.parse_add_sub()
        self.eat("RPAREN")
        
        return base ** exp