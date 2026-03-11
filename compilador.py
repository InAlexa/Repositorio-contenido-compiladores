# compilador.py
import sys
from lexico import identificar_tokens, tokenize_con_posiciones
from parser import Parser
from lista_cosas import imprimir_ast

class Compilador:
    def __init__(self):
        self.tokens = []
        self.ast = None
    
    def compilar(self, codigo_fuente, lenguaje_objetivo="python"):
        """
        Compila código C++ al lenguaje objetivo especificado
        lenguajes soportados: "python", "java"
        """
        print("=" * 50)
        print("PROCESO DE COMPILACIÓN")
        print("=" * 50)
        
        # 1. ANÁLISIS LÉXICO
        print("\n1. ANÁLISIS LÉXICO")
        print("-" * 30)
        self.tokens = identificar_tokens(codigo_fuente)
        print(f"Tokens encontrados: {len(self.tokens)}")
        for i, (tipo, valor) in enumerate(self.tokens[:10]):  # Mostrar primeros 10
            print(f"  {i+1}. {tipo}: '{valor}'")
        if len(self.tokens) > 10:
            print(f"  ... y {len(self.tokens) - 10} más")
        
        # 2. ANÁLISIS SINTÁCTICO
        print("\n2. ANÁLISIS SINTÁCTICO")
        print("-" * 30)
        try:
            parser = Parser(self.tokens)
            self.ast = parser.parsear()
            print("✓ Análisis sintáctico exitoso")
            print("\nAST Generado:")
            imprimir_ast(self.ast)
        except SyntaxError as e:
            print(f"✗ Error sintáctico: {e}")
            return None
        
        # 3. GENERACIÓN DE CÓDIGO
        print(f"\n3. GENERACIÓN DE CÓDIGO ({lenguaje_objetivo.upper()})")
        print("-" * 30)
        
        if lenguaje_objetivo == "python":
            codigo_generado = self.ast.traducir_python()
        elif lenguaje_objetivo == "java":
            codigo_generado = self.ast.traducir_java()
        else:
            print(f"Lenguaje '{lenguaje_objetivo}' no soportado")
            return None
        
        print("✓ Código generado exitosamente")
        return codigo_generado
    
    def guardar_codigo(self, codigo, nombre_archivo):
        """Guarda el código generado en un archivo"""
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write(codigo)
        print(f"\n✓ Código guardado en '{nombre_archivo}'")


def main():
    if len(sys.argv) > 1:
        # Leer archivo de entrada
        with open(sys.argv[1], 'r', encoding='utf-8') as f:
            codigo_fuente = f.read()
        
        # Determinar lenguaje objetivo (por defecto python)
        lenguaje = sys.argv[2] if len(sys.argv) > 2 else "python"
        
        # Compilar
        compilador = Compilador()
        codigo_generado = compilador.compilar(codigo_fuente, lenguaje)
        
        if codigo_generado:
            print("\n" + "=" * 50)
            print("CÓDIGO GENERADO")
            print("=" * 50)
            print(codigo_generado)
            
            # Guardar en archivo
            nombre_salida = f"salida.{'py' if lenguaje == 'python' else 'java'}"
            compilador.guardar_codigo(codigo_generado, nombre_salida)
    else:
        # Modo interactivo
        print("COMPILADOR C++ → Python/Java")
        print("=" * 50)
        print("Ingresa tu código C++ (línea vacía para terminar):")
        
        lineas = []
        while True:
            linea = input()
            if linea.strip() == "":
                break
            lineas.append(linea)
        
        codigo_fuente = "\n".join(lineas)
        
        print("\nSelecciona lenguaje objetivo:")
        print("1. Python")
        print("2. Java")
        opcion = input("Opción (1/2): ").strip()
        
        lenguaje = "python" if opcion == "1" else "java"
        
        compilador = Compilador()
        codigo_generado = compilador.compilar(codigo_fuente, lenguaje)
        
        if codigo_generado:
            print("\n" + "=" * 50)
            print("CÓDIGO GENERADO")
            print("=" * 50)
            print(codigo_generado)


if __name__ == "__main__":
    # Ejemplo de uso
    codigo_ejemplo = """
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
    
    print("EJEMPLO DE COMPILACIÓN")
    print("Código fuente C++:")
    print("-" * 30)
    print(codigo_ejemplo)
    
    compilador = Compilador()
    
    # Traducir a Python
    print("\n" + "=" * 50)
    print("TRADUCCIÓN A PYTHON")
    print("=" * 50)
    codigo_python = compilador.compilar(codigo_ejemplo, "python")
    if codigo_python:
        print(codigo_python)
        compilador.guardar_codigo(codigo_python, "ejemplo.py")
    
    # Traducir a Java
    print("\n" + "=" * 50)
    print("TRADUCCIÓN A JAVA")
    print("=" * 50)
    codigo_java = compilador.compilar(codigo_ejemplo, "java")
    if codigo_java:
        print(codigo_java)
        compilador.guardar_codigo(codigo_java, "Ejemplo.java")
    
    # Ejecutar normalmente el programa
    main()