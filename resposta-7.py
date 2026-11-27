#par ou impar:
#escreva um programa que leia um numero inteiro e informe se ele é par ou impar usando o operador de modulo.
numero = int(input("Digite um número inteiro: "))
if numero % 2 == 0:
    print("O número é par.")
else:
    print("O número é impar.")