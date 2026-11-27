mikaelly = float(input("Digite o valor que possui"))
ingresso = int(input("Digite o valor do ingresso"))
passagem = int(input("Digite o valor da passagem"))
if mikaelly >= ingresso + passagem:
    custos = mikaelly + 100

print("Após o bônus Mikaelly possui:", custos)