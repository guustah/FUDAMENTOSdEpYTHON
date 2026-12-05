#1) Montar um cardapio com base na quantidade de dias que o usuario informar.
dias = int(input("Quantos dias de cardápio você deseja? ")) 

# Montar o cardápio DIFERENTE para cada dia, com base na quantidade de dias informada pelo usuário.
for dia in range(1, dias + 1):
    print(f"\nCardápio do dia {dia}:")
    print("Café da manhã: Ovos mexidos, pão integral e suco de laranja.")
    print("Almoço: Salada de frango grelhado com legumes e arroz integral.")
    print("Lanche da tarde: Iogurte natural com frutas.")
    print("Jantar: Peixe assado com batata doce e brócolis.")

#Em seguida fazer uma lista de compras com base no cardapio da semana, e salvar em um arquivo txt.
with open("lista_de_compras.txt", "w") as f:
    f.write("Lista de compras para o cardápio:\n")
    f.write("- Pão\n")
    f.write("- Manteiga\n")
    f.write("- Café\n")
    f.write("- Arroz\n")
    f.write("- Feijão\n")
    f.write("- Frango\n")
    f.write("- Salada (alface, tomate, cenoura)\n")
    f.write("- Frutas (banana, maçã, laranja)\n")
    f.write("- Suco (laranja, uva)\n")
    f.write("- Legumes (batata, cenoura, abobrinha)\n")