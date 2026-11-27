positivos = 0
negativos = 0

for contador in range(1, 9):
    numero = int(input(f"Digite o {contador}º número: "))

    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1

print("Quantidade de positivos:", positivos)
print("Quantidade de negativos:", negativos)