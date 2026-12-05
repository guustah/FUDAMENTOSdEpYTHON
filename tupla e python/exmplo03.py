#3. Crie uma agenda (dicionário) com 3 contatos (nome → telefone). Peça um nome ao usuário e mostre o telefone; se não existir, mostre "Contato não encontrado" (dica: use .get()).
agenda = {
    "Alice": "123-456-7890",
    "Bob": "234-567-8901",
    "Charlie": "345-678-9012"
}

nome = input("Digite o nome do contato: ")
telefone = agenda.get(nome, "Contato não encontrado")
print(f"Telefone de {nome}: {telefone}")