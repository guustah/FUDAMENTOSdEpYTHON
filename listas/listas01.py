Nome = "Gustavo"
Nome = "Geraldo"

nomes = ["Gustavo", "Geraldo", "Maria", "João"]
#Gustavo = 0
#Geraldo = 1
#Maria = 2
#João = 3

aleatorios = [1.45, 34, "Teste"]
#cada item da lista representa um índice, começando do 0.
#1.45 = 0
#34 = 1
#"Teste" = 2

#-----------------manipulação de listas-----------------

#criar uma lista 
frutas = ["banana", "maçã", "laranja", "uva"]

print(frutas[0]) #acessar o primeiro item da lista
print(frutas[1]) #acessar o segundo item da lista
print(frutas[2]) #acessar o terceiro item da lista
print(frutas[3]) #acessar o quarto item da lista

#adicionar um item na lista
frutas.append("abacaxi") #adiciona o item no final da lista
print(frutas[4]) #acessar o quinto item da lista  

#remover um item da lista
frutas.remove("maçã") #remove o item da lista
frutas.pop(0) #remove o item do índice 0 da lista

frutas.sort(key=str.lower) #ordena a lista em ordem alfabética
print(frutas) #imprimir a lista ordenada

#quero imprimir a quantidade de itens da lista
print(len(frutas)) #imprime a quantidade de itens da lista