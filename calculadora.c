#include <stdio.h>
#include <math.h>

double soma(double a, double b) {
    return a + b;
}

double subtracao(double a, double b) {
    return a - b;
}

double multiplicacao(double a, double b) {
    return a * b;
}

double divisao(double a, double b) {
    if (b == 0) {
        printf("Erro: Divisão por zero não é permitida.\n");
        return 0; // Retorna 0 ou algum valor de erro
    }
    return a / b;
}

double potencia(double base, double expoente) {
    if (base == 0 && expoente <= 0) {
        printf("Erro: Potência de base zero com expoente não positivo não é permitida'.\n");
        return 0;
    }
    return pow(base, expoente);
}

double radiciacao(double numero, double expoente) {
    if (numero < 0) {
        printf("Erro: Raiz quadrada de número negativo não é permitida.\n");
        return 0; // Retorna 0 ou algum valor de erro
    }
    return pow(numero, expoente);
}

double fatoral(double numero) {
    int fatorial = 0;
    for (int i = 1; i <= numero; i ++){
        fatorial += numero * i;
    }
    return fatorial;
}

double area_quadrado(double lado) {
    return pow(lado, 2);
}

double area_retangulo(double base, double altura) {
    return base * altura;
}

double area_triangulo(double base, double altura) {
    return (base * altura) / 2;
}

double perimetro_figura(double lado, int num_lados) {
    return lado * num_lados;
}

double area_circulo(double raio) {
    return M_PI * pow(raio, 2);
}

double perimetro_circulo(double raio) {
    return 2 * M_PI * raio;
}

double achar_delta(double a, double b, double c) {
    return pow(b, 2) - 4 * a * c;
}

double achar_raizes(double a, double b, double c, int tipo) {
    double delta = achar_delta(a, b, c);
    if (delta < 0) {
        printf("Erro: Raízes complexas não são permitidas.\n");
        return 0;
    }
    if (tipo == 1) {
        return (-b + sqrt(delta)) / (2 * a);
    } else {
        return (-b - sqrt(delta)) / (2 * a);
    }   
}


