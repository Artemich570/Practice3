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
