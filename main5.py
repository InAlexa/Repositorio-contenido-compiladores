import main4

codigo_fuente = """
int suma(int a, int b) {
    return a + b;
}
""" #son 16 tokens los que tiene que extraer

tokens = main4.identificar_tokens(codigo_fuente)
print(tokens)
print("Tokens encontrados")
for tipo, valor in tokens:
    print(f'{tipo}; {valor}')