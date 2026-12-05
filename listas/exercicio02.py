#2)Peça ao usuário 4 números, guarde numa lista e mostre a soma e o maior número.
numeros = []
for i in range(4):
    numero = float(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)

soma = sum(numeros)
maior = max(numeros)

print(f"A soma dos números é: {soma}")
print(f"O maior número é: {maior}")
