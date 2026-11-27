#Desconto em compras
#se a quantidade de maças compradas for menor que 12, cada uma custa 0,30.
#se for12 ou mais, cada uma custa 0,25 calcule o valor total da compra
quantidade = int(input("Digite a quantidade de maçãs compradas: "))
if quantidade < 12:
    preco = 0.30
else:
    preco = 0.25

valor_total = quantidade * preco
print(f"O valor total da compra é: R$ {valor_total:.2f}")