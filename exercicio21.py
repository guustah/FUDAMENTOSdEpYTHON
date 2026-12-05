# 21) Faça um programa que receba 15 números inteiros e imprima na tela

total = 0

for x in range (1, 16) :
    n  = int(input("Digite um numero: "))
    total = total + n 

print(f"Soma total dos valores: {total}")