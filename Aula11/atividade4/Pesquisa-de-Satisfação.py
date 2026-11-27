soma = 0

for cliente in range(1, 6):
    nota = int(input(f"Digite a nota do cliente {cliente}: "))
    soma += nota

media = soma / 5

print("Soma das notas:", soma)
print("Média de satisfação:", media)
