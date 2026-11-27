# Função para calcular o valor total da compra
def calcular_compra(preco, quantidade):
    total = preco * quantidade
    return total

# Dados da compra
preco_unitario = 12.50
quantidade_produtos = 4

# Armazenando o resultado em uma variável
valor_total = calcular_compra(preco_unitario, quantidade_produtos)

# Exibindo o valor final
print("Valor total da compra: R$", valor_total)