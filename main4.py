#(lexico.py)

import re
token_patron = {
    "KEYWORD": r'\b(if|else while|return|int|float|void)\b',
    "IDENTIFIER": r'\b[a-zA-Z_][a-zA-Z0-9_]*\b',
    "NUMBER": r'\b\d+(\.\d+)?\b',
    "OPERATOR": r'[+\-*/=<>]',
    "DELIMITER": r'[(),;{}]',
    "WHITESPACE": r'\s+',
    
}

    
def identficar_toker(texto):
    patron_general = "|".join(f"()")
    patron_regex = re.compile(patron_general)
    
    tokens_encontrados = []
    for match in patron_regex.finditer(texto):
        for token, valor in match.groupdict().items():
            if valor is not None and token != "WHITESPACE":
                tokens_encontrados.append((token, valor))
    return tokens_encontrados