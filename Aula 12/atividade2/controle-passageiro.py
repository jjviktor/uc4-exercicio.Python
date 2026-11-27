passageiros = ["Miguel", "Giuliany", "Rhaldney", "Mikaelly", "Kauany"]

print("Passageiros:", passageiros)

passageiros.append("Cauã")

# Remove apenas se existir na lista
if "Jonatha" in passageiros:
    passageiros.remove("Jonatha")

passageiros[3] = "Anna"

print("Quantidade de passageiros:", len(passageiros))

print("\nLista de passageiros:")
for passageiro in passageiros:
    print(passageiro)
