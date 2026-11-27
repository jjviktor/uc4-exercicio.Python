quantidade = int(input("Digite a quantidade de jogos"))
valor = float(input("Digite o valor gasto"))
pontos = int(input("Digite a pontuação inicial"))
if  quantidade >= 3 and valor > 500:
    pontos = pontos + 200

print("A pontuação final é:", pontos)