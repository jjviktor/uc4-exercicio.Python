total = 0

for dia in range(1, 6):
    deposito = float(input(f"Digite o depósito do dia {dia}: "))
    total += deposito

print("Total depositado:", total)