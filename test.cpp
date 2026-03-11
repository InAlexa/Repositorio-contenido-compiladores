// test.cpp
#include <iostream>
using namespace std;

int factorial(int n) {
    if (n <= 1) {
        return 1;
    } else {
        return n * factorial(n - 1);
    }
}

int main() {
    int numero = 5;
    int resultado = factorial(numero);
    
    cout << "El factorial de " << numero << " es: " << resultado << endl;
    
    int a = 10;
    int b = 20;
    int suma = a + b;
    
    cout << "La suma de " << a << " y " << b << " es: " << suma << endl;
    
    return 0;
}