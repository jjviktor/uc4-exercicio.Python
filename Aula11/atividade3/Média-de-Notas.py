soma = 0

for contador in range(1, 5):
    nota = float(input(f"Digite a {contador}ª nota: "))
    soma += nota

media = soma / 4

print("Média final:", media)
