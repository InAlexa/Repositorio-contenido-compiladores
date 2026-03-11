from lista_cosas import *
#codigo del analizador sintactico
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        
    def obtener_token_actual(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None
    pass

    def coincidir(self, tipo_esperado):
        token_actual = self.obtener_token_actual()
        if token_actual and token_actual[0] == tipo_esperado:
            self.pos += 1
            return token_actual
        else:
            raise SyntaxError(f'Error sintáctico: se esperaba {tipo_esperado}, pero s encontró: {token_actual}')
        
    def parsear(self):
        return self.funcion()
        
    def funcion(self):
        tipo_retorno = self.coincidir('KEYWORD')
        nombre_funtion = self.coincidir('IDENTIFIER')
        self.coincidir('DELIMITER')
        if nombre_funtion == 'main':
            parametros = []
        else:
            parametros = self.parametros()
        self.coincidir('DELIMITER')
        self.coincidir('DELIMITER')
        cuerpo = self.cuerpo()
        self.coincidir('DELIMITER')
        return NodoFuncion(tipo_retorno, nombre_funtion, parametros, cuerpo)
        
    def parametros(self):
        lista_parametros = []
        #reglas para parámetros: int IDENTIFIER (, int IDENTIFIER)*
        tipo = self.coincidir('KEYWORD')
        nombre = self.coincidir('IDENTIFIER')
        lista_parametros.append(NodoParametro(tipo, nombre))
        while self.obtener_token_actual() and self.obtener_token_actual[1] == ',':
            self.coincidir('DELIMITER')
            tipo = self.coincidir('KEYWORD')
            nombre = self.coincidir('IDENTIFIER')
            lista_parametros.append(NodoParametro(tipo, nombre))
        return lista_parametros
    
    def cuerpo(self):        
        """tipo = self.coincidir('KEYWORD')
        nombre = self.coincidir('IDENTIFIER')
        operador = self.coincidir('OPERATOR')
        nombre = self.coincidir('IDENTIFIER')
        self.coincidir('DELIMITER')"""
        instrucciones = []
        while self.obtener_token_actual() and self.obtener_token_actual()[1] == '}':
            if self.obtener_token_actual()[1] == 'return':
                instrucciones.append(self.retorno())
            else:
                instrucciones.append(self.asignacion())
        return instrucciones
        
    def asignacion(self):
        tipo = self.coincidir('KEYWORD')
        nombre = self.coincidir('IDENTIFIER')
        operador = self.coincidir('OPERATOR') #se espera un igual =
        expersion = self.expresion() #aun no hay
        self.coincidir('DELIMITER')
        return NodoAsignacion(tipo, nombre, expresion)
        pass
    
    def retorno(self):
        self.coincidir('KEYWORD')
        expresion = self.expresion()
        self.coincidir('DELIMITER')
        return NodoRetorno(expresion)
        
        pass
    
    def expresion(self):
        izquierda = self.termino()
        while self.obtener_token_actual() and self.obtener_token_actual()[0] == 'OPERATOR':
            operador = self.coincidir('OPERATOR')
            derecha = self.termino()
            izquierda = NodoOperacion(izquierda, operador, derecha)
        return izquierda
    
    def termino(self):
        token = self.obtener_token_actual()
        if token[0] == 'NUMBER':
            return NodoNumero(self.coincidir('NUMBER'))
        elif token[0] == 'IDENTIFIER':
            identificador = self.coincidir('IDENTIFIER')
            if self.obtener_token_actual() and self.obtener_token_actual()[1] == self.coincidir('DELIMITER'):
                argumentos = self.llamadaFuncion()
                self.coincidir('DELIMITER')
                return NodoLlamada(identificador[1], argumentos)
            else:
                return NodoIdentificador(identificador)
        else:
            raise SyntaxError(f'Expresión no válida: {token}')
        pass
    
    def imprimir_ast(nodo):
        if isinstance(nodo, NodoFuncion):
            return {'Funcion': nodo.nombre,
                    'Parametros': [imprimir_ast(p) for p in nodo.parametros],
                    'Cuerpo': [imprimir_ast(c) for c in nodo.cuerpo]}
        elif isinstance(nodo, NodoParametro):
            return {'Parameto': nodo.nombre, 'Tipo': nodo.tipo }
        elif isinstance(nodo, NodoAsignacion):
            return {'Asignación': nodo.nombre, 'Expresión': imprimir_ast(nodo.expresion)}
        elif isinstance(nodo, NodoOperacion):
            return {'Operación': nodo.operador,
                    'Izquierda': imprimir_ast(nodo.izquierda),
                    'Derecha': imprimir_ast(nodo.derecha)}
        elif isinstance(nodo, NodoRetorno):
            return{'Return': imprimir_ast(nodo.expresion)}
        elif isinstance(nodo, NodoIdentificador):
            return {'Identificador': nodo.nombre}
        elif isinstance(nodo, NodoNumero):
            return {'Numero': nodo.valor}
        else:
            return {}
            
            
    nodoExp = NodoOperacion(NodoNumero)