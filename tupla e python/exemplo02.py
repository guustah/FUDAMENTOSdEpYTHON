#2. Crie um dicionário de um produto (nome, preço, estoque). Aumente o preço em 10% e adicione a chave "categoria".
produto = {
    "nome": "Notebook",
    "preço": 5000.00,
    "estoque": 10
}

# Aumentar o preço em 10%
produto["preço"] *= 1.1

# Adicionar a chave "categoria"
produto["categoria"] = "Eletrônicos"

print(produto)