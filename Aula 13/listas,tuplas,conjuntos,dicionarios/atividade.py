# Lista de livros cadastrados
livros = ["Dom Casmurro", "1984", "O Pequeno Príncipe", "Harry Poter"]

# Exibindo todos os livros cadastrados
print("Livros cadastrados:")
print(livros)

# Adicionando o livro "O Hobbit"
livros.append("O Hobbit")

# Removendo o livro "1984"
livros.remove("1984")

# Adicionando "A Revolução dos Bichos" na segunda posição
livros.insert(1, "A Revolução dos Bichos")

# Organizando os livros em ordem alfabética
livros.sort()

# Exibindo a lista organizada
print("\nLivros organizados:")
print(livros)

# Exibindo a quantidade total de livros
print("\nQuantidade total de livros:", len(livros))