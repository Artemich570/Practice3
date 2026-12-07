import re

TOKEN_SPEC = [
    ("NUMBER", r"-?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?"),
    ("POW", r"\bpow\b"),
    ("NAME", r"[a-zA-Z]+"),
    ("ASSIGN", r"="),
    ("LBRACE", r"\{"),
    ("RBRACE", r"\}"),
    ("LPAREN", r"\("),
    ("RPAREN", r"\)"),
    ("COMMA", r","),
    ("PIPE", r"\|"),
    ("PLUS", r"\+"),
    ("MINUS", r"-"),
    ("SKIP", r"[ \t\r\n]+"),
    ("MISMATCH", r"."),
]

MASTER_RE = re.compile(
    "|".join(f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPEC)
)

def tokenize(text):
    """Разбивает входной текст на список токенов."""
    tokens = []
    for match in MASTER_RE.finditer(text):
        kind = match.lastgroup
        value = match.group()
        if kind == "SKIP":
            continue
        if kind == "MISMATCH":
            raise SyntaxError(f"Неизвестный символ: {value!r}")
        tokens.append((kind, value))
    tokens.append(("EOF", ""))
    return tokens