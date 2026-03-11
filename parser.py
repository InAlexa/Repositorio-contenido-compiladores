# parser.py
from lista_cosas import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
    
    def obtener_token_actual(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None
    
    def coincidir(self, tipo_esperado):
        token_actual = self.obtener_token_actual()
        if token_actual and token_actual[0] == tipo_esperado:
            self.pos += 1
            return token_actual
        else:
            raise SyntaxError(f'Error sintáctico: se esperaba {tipo_esperado}, pero se encontró: {token_actual}')
    
    def parsear(self):
        return self.programa()
    
    def programa(self):
        """Programa: (Include | UsingNamespace | Funcion)*"""
        elementos = []
        
        while self.pos < len(self.tokens):
            token_actual = self.obtener_token_actual()
            
            if token_actual and token_actual[0] == 'INCLUDE':
                elementos.append(self.include_directive())
            elif token_actual and token_actual[1] == 'using':
                elementos.append(self.using_namespace())
            else:
                elementos.append(self.funcion())
        
        return NodoPrograma(elementos)
    
    def include_directive(self):
        token = self.coincidir('INCLUDE')
        return NodoInclude(token[1])
    
    def using_namespace(self):
        token = self.coincidir('NAMESPACE')
        return NodoUsingNamespace(token[1])
    
    def funcion(self):
        tipo_retorno = self.coincidir('TYPE') if self.obtener_token_actual()[0] == 'TYPE' else self.coincidir('KEYWORD')
        nombre_funcion = self.coincidir('IDENTIFIER')
        self.coincidir('DELIMITER')  # (
        parametros = self.parametros()
        self.coincidir('DELIMITER')  # )
        self.coincidir('DELIMITER')  # {
        cuerpo = self.cuerpo()
        self.coincidir('DELIMITER')  # }
        return NodoFuncion(tipo_retorno, nombre_funcion, parametros, cuerpo)
    
    def parametros(self):
        lista_parametros = []
        
        if self.obtener_token_actual() and self.obtener_token_actual()[1] != ')':
            tipo = self.coincidir('TYPE')
            nombre = self.coincidir('IDENTIFIER')
            lista_parametros.append(NodoParametro(tipo, nombre))
            
            while self.obtener_token_actual() and self.obtener_token_actual()[1] == ',':
                self.coincidir('DELIMITER')
                tipo = self.coincidir('TYPE')
                nombre = self.coincidir('IDENTIFIER')
                lista_parametros.append(NodoParametro(tipo, nombre))
        
        return lista_parametros
    
    def cuerpo(self):
        instrucciones = []
        
        while self.obtener_token_actual() and self.obtener_token_actual()[1] != '}':
            token_actual = self.obtener_token_actual()
            
            if token_actual[1] == 'return':
                instrucciones.append(self.retorno())
            elif token_actual[1] == 'cout':
                instrucciones.append(self.print_statement())
            elif token_actual[0] == 'TYPE':
                instrucciones.append(self.declaracion_asignacion())
            elif token_actual[0] == 'IDENTIFIER':
                # Podría ser asignación o llamada a función
                siguiente = self.tokens[self.pos + 1] if self.pos + 1 < len(self.tokens) else None
                if siguiente and siguiente[1] == '=':
                    instrucciones.append(self.asignacion())
                elif siguiente and siguiente[1] == '(':
                    instrucciones.append(self.llamada_funcion_stmt())
                else:
                    instrucciones.append(self.expresion_stmt())
            else:
                instrucciones.append(self.expresion_stmt())
        
        return instrucciones
    
    def print_statement(self):
        """cout << expresion [<< expresion]* ;"""
        self.coincidir('IDENTIFIER')  # cout
        self.coincidir('PRINT')  # <<
        
        expresiones = [self.expresion()]
        
        while self.obtener_token_actual() and self.obtener_token_actual()[1] == '<<':
            self.coincidir('PRINT')
            expresiones.append(self.expresion())
        
        self.coincidir('DELIMITER')  # ;
        
        return NodoPrint(expresiones)
    
    def declaracion_asignacion(self):
        tipo = self.coincidir('TYPE')
        nombre = self.coincidir('IDENTIFIER')
        
        if self.obtener_token_actual() and self.obtener_token_actual()[1] == '=':
            self.coincidir('OPERATOR')
            expresion = self.expresion()
        
        self.coincidir('DELIMITER')  # ;
        
        return NodoDeclaracion(tipo, nombre, expresion if 'expresion' in locals() else None)
    
    def asignacion(self):
        nombre = self.coincidir('IDENTIFIER')
        self.coincidir('OPERATOR')  # =
        expresion = self.expresion()
        self.coincidir('DELIMITER')  # ;
        return NodoAsignacion(nombre, expresion)
    
    def retorno(self):
        self.coincidir('KEYWORD')  # return
        expresion = self.expresion()
        self.coincidir('DELIMITER')  # ;
        return NodoRetorno(expresion)
    
    def expresion(self):
        izquierda = self.termino()
        
        while self.obtener_token_actual() and self.obtener_token_actual()[0] == 'OPERATOR' and self.obtener_token_actual()[1] in '+-':
            operador = self.coincidir('OPERATOR')
            derecha = self.termino()
            izquierda = NodoOperacion(izquierda, operador, derecha)
        
        return izquierda
    
    def termino(self):
        izquierda = self.factor()
        
        while self.obtener_token_actual() and self.obtener_token_actual()[0] == 'OPERATOR' and self.obtener_token_actual()[1] in '*/':
            operador = self.coincidir('OPERATOR')
            derecha = self.factor()
            izquierda = NodoOperacion(izquierda, operador, derecha)
        
        return izquierda
    
    def factor(self):
        token = self.obtener_token_actual()
        
        if token[0] == 'NUMBER':
            return NodoNumero(self.coincidir('NUMBER'))
        elif token[0] == 'STRING':
            return NodoString(self.coincidir('STRING'))
        elif token[0] == 'IDENTIFIER':
            identificador = self.coincidir('IDENTIFIER')
            
            # Verificar si es una llamada a función
            if self.obtener_token_actual() and self.obtener_token_actual()[1] == '(':
                self.coincidir('DELIMITER')  # (
                argumentos = self.argumentos()
                self.coincidir('DELIMITER')  # )
                return NodoLlamada(identificador[1], argumentos)
            else:
                return NodoIdentificador(identificador)
        elif token[1] == '(':
            self.coincidir('DELIMITER')
            expr = self.expresion()
            self.coincidir('DELIMITER')
            return expr
        else:
            raise SyntaxError(f'Expresión no válida: {token}')
    
    def argumentos(self):
        argumentos = []
        
        if self.obtener_token_actual() and self.obtener_token_actual()[1] != ')':
            argumentos.append(self.expresion())
            
            while self.obtener_token_actual() and self.obtener_token_actual()[1] == ',':
                self.coincidir('DELIMITER')
                argumentos.append(self.expresion())
        
        return argumentos
    
    def llamada_funcion_stmt(self):
        nombre = self.coincidir('IDENTIFIER')
        self.coincidir('DELIMITER')  # (
        argumentos = self.argumentos()
        self.coincidir('DELIMITER')  # )
        self.coincidir('DELIMITER')  # ;
        return NodoLlamadaFuncionStmt(nombre[1], argumentos)
    
    def expresion_stmt(self):
        expr = self.expresion()
        self.coincidir('DELIMITER')  # ;
        return NodoExpresionStmt(expr)