# lexico.py
import re

def identificar_tokens(texto):
    # Patrones para tokens en C++
    token_patron = {
        "KEYWORD": r'\b(if|else|while|return|int|float|void|print|cout|cin)\b',
        "TYPE": r'\b(int|float|double|char|void|string)\b',
        "IDENTIFIER": r'\b[a-zA-Z_][a-zA-Z0-9_]*\b',
        "NUMBER": r'\b\d+(\.\d+)?\b',
        "STRING": r'"[^"]*"',
        "OPERATOR": r'[+\-*/=<>!]=?|&&|\|\|',
        "DELIMITER": r'[(),;{}]',
        "WHITESPACE": r'\s+',
        "INCLUDE": r'#include\s*<[^>]+>',
        "NAMESPACE": r'using\s+namespace\s+std;',
        "PRINT": r'<<|>>',
        "UNKNOWN": r'.'  # Para capturar cualquier otro carácter
    }
    
    # Combinar todos los patrones en una expresión regular
    patron_general = '|'.join(f'(?P<{tipo}>{patron})' for tipo, patron in token_patron.items())
    patron_regex = re.compile(patron_general)
    
    tokens_encontrados = []
    for match in patron_regex.finditer(texto):
        for tipo, valor in match.groupdict().items():
            if valor is not None and tipo != "WHITESPACE" and tipo != "UNKNOWN":
                tokens_encontrados.append((tipo, valor))
            elif tipo == "UNKNOWN" and valor is not None and not valor.isspace():
                print(f"Advertencia: Token desconocido '{valor}'")
    
    return tokens_encontrados

def tokenize_con_posiciones(texto):
    """Versión mejorada que también guarda la posición de cada token"""
    tokens = []
    lineas = texto.split('\n')
    
    for num_linea, linea in enumerate(lineas, 1):
        tokens_linea = identificar_tokens(linea)
        for token in tokens_linea:
            tokens.append({
                'tipo': token[0],
                'valor': token[1],
                'linea': num_linea
            })
    
    return tokens

# Ejemplo de uso
if __name__ == "__main__":
    codigo_prueba = """
    #include <iostream>
    using namespace std;
    
    int suma(int a, int b) {
        return a + b;
    }
    
    int main() {
        int x = 5;
        int y = 10;
        cout << "La suma es: " << suma(x, y) << endl;
        return 0;
    }
    """
    
    tokens = identificar_tokens(codigo_prueba)
    print("Tokens encontrados:")
    for tipo, valor in tokens:
        print(f"{tipo}: '{valor}'")