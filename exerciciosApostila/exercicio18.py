#18. Carrinho de compras: utilize o catálogo {"pão": 5.0, "leite": 6.0, "ovo": 1.0}. Solicite três produtos e suas quantidades positivas. Ignore produtos inexistentes, exibindo um aviso. Calcule o total da compra.
catalogo = {"pão": 5.0, "leite": 6.0, "ovo": 1.0}
carrinho = {}
total = 0

for i in range(3):
    produto = input(f"Digite o nome do produto {i+1}: ")
    quantidade = int(input(f"Digite a quantidade de {produto}: "))
    
    if produto in catalogo:
        carrinho[produto] = quantidade
        total += catalogo[produto] * quantidade
    else:
        print(f"Produto '{produto}' não encontrado no catálogo.")

print(f"Total da compra: R$ {total:.2f}")