#lista de cosas que hicimos anteriormente
# Análisis léxico
# Patrones que hemos identificado: 
# Ejercicio: modificar el nalizador y agregar la asignacion de variables y operaciones aritmeticas un tanto mas complejas
# Un arbol de sintaxis abstracta es una representacion esctructurada de la sintaxis del codigo fuente, pero sin incluir detalles innecesarios de la gramatica. A diferencia del arbol de sintaxis completa el cosidof AST omite reglas gramaticales reduntates y s enfoca en la semántica del programa
# se crea un arbol para separar las operaciones aritmeticas
# cada instruccion debe de tener una estructura de arbol

#traduccion a python, traduccion a ensamblador

#Definir las clases del AST
# Nodo AST
# Nodo Funcion                          
        # NodoParámetro
# Nodo Asignación
# 
# Código

class NodoAST:
    #CLASE PARA TODOS LOS NODOS DEL AST
    #
    def traducirPy(self): #  traducir de C++ a Python
        raise NotImplementedError('Método TraducirPy() no implementado en este Nodo.')
    
    def traducirRuby(self):
        raise NotImplementedError('Método TraducirRuby() no implementado en este Nodo.')
        
    def generarCodigo(self): #traducir de C++ a ensamblador
        raise NotImplementedError('Método generarCodigo() no implementado en este Nodo.')
    
# nodo programa

class NodoPrograma(NodoAST):
    # este nodo representa a un programa completo
    
    def __init__(self, funciones, main):
        self.variables = []
        self.funciones = funciones
        self.main = main
    
    def generarCodigo(self):
        codigo = ["Section .text", "global _start"]
        data = ["section .bss"]
        for funcion in self.funciones:
            codigo.append(funcion.generarCodigo())
            self.variables.append(funcion.cuerpo[0].tipo[1], funcion.cuerpo[0].nombre[1])
            if len(funcion.parametros) > 0:
                for parametro in funcion.parametros:
                    self.variables.append((parametro.tipo[1], parametro.nombre[1]))
                pass
        pass
    
        
class NodoLlamada(NodoAST):
    def __init__(self, nombref, argumentos):
        self.identificador = nombref
        self.argumentos = argumentos
        
    
class NodoFuncion(NodoAST):
    #nodo que representa la funcion
    def __init__(self, tipo, nombre, parametros, cuerpo):
        self.tipo = tipo
        self.nombre = nombre
        self.parametros = parametros
        self.cuerpo = cuerpo
    
    def traducirPy(self):
        params = ". ".join(p.traducirPy() for p in self.parametros)
        cuerpo = "\n    ".join(c.tradcucirPy() for c in self.cuerpo)
        return f'def {self.nombre[1]} ({params}) :\n    :{cuerpo}'

class NodoParametro(NodoAST):
    def __init__(self, tipo, nombre):
        self.tipo = tipo 
        self.nombre = nombre
    
    def traducirPy(self):
        return self.nombre[1]
    
class NodoAsignacion(NodoAST):
    def __init__(self, nombre, expresion):
        self.nombre = nombre
        self.expresion =  expresion
    
    def traducirPy(self):
        return f'{self.nombre[1]} = {self.expresion.traducirPy()}'

class NodoOperacion(NodoAST):
    def __init__(self, izquierda, operador, derecha):
        self.izquierda = izquierda
        self.operador = operador
        self.derecha = derecha  
                
    def traducirPy(self):
        return f'{self.izquierda.traducirPy()} {self.operador[1]} {self.derecha.traducirPy()}'

class NodoRetorno(NodoAST):
    def __init__(self, expresion):
        self.expresion = expresion
    
    def traducirPy(self):
        return f'return {self.expresion.traducirPy()}'

class NodoIdentificador(NodoAST):
    def __init__(self, nombre):
        self.nombre = nombre
    
    def traducirPy(self):
        return self.nombre[1]

class NodoNumero(NodoAST):
    def __init__(self, valor):
        self.valor = valor
    
    def traducirPy(self):
        return str(self.valor[1])
    
    
    
    
    #PRINT COMO INSTRUCCION Y TRADUCCIONES (EL COMPILADOR ES C++, ASI QUE TRADUCIRLO A PYTHON Y A OTRO LENGUAJE)