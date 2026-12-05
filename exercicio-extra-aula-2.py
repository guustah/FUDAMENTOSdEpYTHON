#exercicio 25
horas = int(input("Qual foi o valor total de horas permanecidas no estacionamento?: "))

if horas < 0 :
    print("Valor apresentado invalido.")

elif horas <= 2 :
    print("R$ 8.00")

elif horas <= 5:
    print(f"Total a pagar de R$ {8 + (horas-2)*3:.2f}")

else:
    print(f"Total a pagar de R$ {20 + (horas-5)*2:.2f}") 

