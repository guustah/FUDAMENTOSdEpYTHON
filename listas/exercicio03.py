#3)Dada a lista [3, 8, 1, 9, 4, 7], crie uma nova lista só com os números maiores que 5 (dica: use for e if).
lista = [3, 8, 1, 9, 4, 7]
nova_lista = []
for numero in lista:
    if numero > 5:
        nova_lista.append(numero)
print(nova_lista)

#depois coloar em ordem.
nova_lista.sort()
print(nova_lista)
