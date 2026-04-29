# Lista para armazenar os alunos
alunos = []

# Função para classificar o aluno
def classificar(nota):
    if nota >= 7:
        return "Aprovado"
    elif nota >= 5:
        return "Recuperação"
    else:
        return "Reprovado"

# Função para calcular média da turma
def calcular_media(lista):
    soma = 0
    for aluno in lista:
        soma += aluno["nota"]
    
    if len(lista) > 0:
        return soma / len(lista)
    else:
        return 0

# Loop para cadastrar vários alunos
while True:

    # Nome (não precisa de try pois é texto)
    nome = input("Digite o nome do aluno: ")

    # Validação da idade
    while True:
        try:
            idade = int(input("Digite a idade: "))
            if idade <= 0:
                print("Idade inválida!")
                continue
            break
        except ValueError:
            print("Digite um número válido!")

    # Validação da nota
    while True:
        try:
            nota = float(input("Digite a nota: "))
            if nota < 0 or nota > 10:
                print("Nota deve ser entre 0 e 10!")
                continue
            break
        except ValueError:
            print("Digite um valor válido!")

    # Criando dicionário do aluno
    aluno = {
        "nome": nome,
        "idade": idade,
        "nota": nota
    }

    # Adicionando na lista
    alunos.append(aluno)

    # Pergunta se quer continuar
    continuar = input("Deseja cadastrar outro aluno? (s/n): ").lower()
    if continuar != 's':
        break

# Contadores
aprovados = 0
recuperacao = 0
reprovados = 0

# Exibindo resultados
print("\n--- RESULTADOS ---")

for aluno in alunos:
    situacao = classificar(aluno["nota"])

    print(f"Nome: {aluno['nome']}")
    print(f"Idade: {aluno['idade']}")
    print(f"Nota: {aluno['nota']}")
    print(f"Situação: {situacao}\n")

    # Contagem
    if situacao == "Aprovado":
        aprovados += 1
    elif situacao == "Recuperação":
        recuperacao += 1
    else:
        reprovados += 1

# Média da turma
media = calcular_media(alunos)

print(f"Média da turma: {media:.2f}")
print(f"Aprovados: {aprovados}")
print(f"Recuperação: {recuperacao}")
print(f"Reprovados: {reprovados}")