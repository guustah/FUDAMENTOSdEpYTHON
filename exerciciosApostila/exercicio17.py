#17. Cadastro de alunos: solicite nome e duas notas de três alunos. Armazene cada aluno em um dicionário dentro de uma lista. Exiba nome, média e situação (aprovado se média >= 7).
alunos = []

for i in range(3):
    nome = input(f"Digite o nome do aluno {i+1}: ")
    nota1 = float(input(f"Digite a primeira nota de {nome}: "))
    nota2 = float(input(f"Digite a segunda nota de {nome}: "))
    
    aluno = {
        "nome": nome,
        "notas": [nota1, nota2],
        "média": (nota1 + nota2) / 2,
        "situação": "Aprovado" if (nota1 + nota2) / 2 >= 7 else "Reprovado"
    }
    
    alunos.append(aluno)

for aluno in alunos:
    print(f"Nome: {aluno['nome']}")
    print(f"Média: {aluno['média']}")
    print(f"Situação: {aluno['situação']}")
    print()