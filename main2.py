#tokenizar
#cada línea se debe de romper en tokens y luego tipizar en tokens

import re
import pandas as pd 
def tokenize(texto):
    tokens = []
    keywords = re.compile(r'\b(if|else|while|then)\b') #hay que añadirle el espacio al inicio
    #si quiero escribir más de un patron, osea que dice que busque lo que esta dentro del paréntesis (if|else|while). El \b delimita 
    identificador = re.compile(r'[a-zA-Z][a-zA-Z0-9]*') #se usa lo de 0-9 y no \d porque estamos trabajando con una cadena
    numero = re.compile(r'\d+')
    
    operadores = re.compile(r'[\+\-\*\/]') #hay que ponerle un escape para que lo tome como simbolo operador y no como simbolo normal
    delimitador = re.compile(r'[()]|;')
    
    #recorrer palabra por palabra y asignar tipos
    #tomar linea de texto y romperla
    for palabra in texto.split():
        if keywords.match(palabra):
            tokens.append(('Keyword', palabra))
        elif identificador.match(palabra):
            tokens.append(('Identificador', palabra))
        elif numero.match(palabra):
            tokens.append(('Número', palabra))
        elif operadores.match(palabra):
            tokens.append(('Operador', palabra))
        elif delimitador.match(palabra):
            tokens.append(('Delimitador', palabra))
        else:
            print(f'Token desconocido: {palabra}')
            
#Ejemplo de uso
def main():
    texto = 'if x > 5 then ( y = y + 1 ) ; else z = z - 1 ; @'
    tokens = tokenize(texto)
    print(tokens)

    #un keyword debe de estar seguido de un identificador, a avr debe de ser un identificador

    tabla = pd.DataFrame(tokens, columns=['Tipo', 'Valor'])
    print(tabla)
    
    #linea de montaje
    
    resumen = pd.DataFrame(tabla['Tipo'].value_counts())
    
    resumen['Entrados'] = ''
    print(resumen)
    
    tabla[tabla['Tipo']=='Identificador']['Valor'].unique()
    
    
    
    #el .tolist solo a una columna
main()

"""hay que detallar que tipo de datos es el de la variable o el dato
tipo de dato -> identificador ->seguido de un signo igual = -> asignacion
ej:                             int a = 3

como hacer para definir esa regla

"""