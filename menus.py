#criar um menu de opções 

print()
print()
print("|************************************|")
print("|          Programa Números          |")
print("|               Python               |")
print("|             Versão 1.0             |")
print("|************************************|")
print()
print()

#escolha uma opção:
# 1) soma total
# 2) Tabuada

#desenhe o menu
print("Escolha uma opção:")
print("\t 1) Soma total")
print("\t 2) Tabuada")
print()
opçao = int(input("Opção: "))#captura a opção do usuario

if opçao == 1 :
    print("Você escolheu a opção 1")
    total = 0

    for x in range(1, 3) :
        n = int(input("Digite um numero: "))
        total = total + n 

    print(f"Soma total dos valores: {total}")

else :
    print("Você escolheu a opção 2")
    for tabuada in range(1, 11) :
        print(f"Tabuada do {tabuada}")

    print(f"{tabuada} x 1 = {tabuada * 1}")
    print(f"{tabuada} x 2 = {tabuada * 2}")
    print(f"{tabuada} x 3 = {tabuada * 3}")
    print(f"{tabuada} x 4 = {tabuada * 4}")
    print(f"{tabuada} x 5 = {tabuada * 5}")
    print(f"{tabuada} x 6 = {tabuada * 6}")
    print(f"{tabuada} x 7 = {tabuada * 7}")
    print(f"{tabuada} x 8 = {tabuada * 8}")
    print(f"{tabuada} x 9 = {tabuada * 9}")
    print(f"{tabuada} x 10 = {tabuada * 10}")