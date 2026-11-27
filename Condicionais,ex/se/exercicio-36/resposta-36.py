Situação_do_cliente = input("voce ta cadastrado (S/N)")
Cidade_de_entrega = input("Insira a cidade")

if Situação_do_cliente == "S":
    if Cidade_de_entrega == "Enjoa":
        print("entrega é liberada.")
    else:
        print("análise logística.")

elif Situação_do_cliente == "N":
    if Cidade_de_entrega == "Enjoa":
        print("cadastro antes da entrega.")
    else:
        print("entrega não permitida.")
