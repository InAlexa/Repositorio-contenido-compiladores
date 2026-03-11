#parser es el analizador 
#3 analisis: lexico, sintactico, logico

#1. crear el parser
#implementar el analizador de los tokens
#recibe un token
#verificar si está bien escrito
"""
def parse(tokens):
#funcion aux para consumir cada token
    def consume(tipo_esperado):
    global token_actual
    if token_actual[0] == tipo_esperado:
        global indice_token
        token_actual = tokens[indice_token]
        indice_token += 1
    else:
        #deterner la ejecución
        raise Exception(f'Se esperaba {tipo_esperado}, pero se encontró {token_actual[0]}')
    
    # reglas de produccion como funciones
    def E():
        # Implementar la regla de producción de expresiones
        T()
        while token_actual[0] in ['+', '-']:
            operador = token_actual[1]
            consume('Operador')
            T()
    def T():
    #implementacion de la regla de produccon de terminos
    
    def F():
    "implementacion de la regla de prodcuccion de factores
    
# inicializacion de variables
global token_actual, indice_token
token_actual = tokens[0]
indice_token[1]

#inicial el analisis
E()

"Si se consumieron todos los tokens, el analisis fue exitoso
if indice_token == len(tokens):
    return True
else:
    raise Exception('Error de sintaxis')
    

            
    """