print("===== SISTEMAS DE NOTAS =====")
nome_aluno1 = input("Digite o nome do 1ªaluno: ")
nota_aluno1_primeira_nota = float(input("Digite a 1ªnota: "))
nota_aluno1_segunda_nota = float(input("Digite a 2ªnota: "))

nome_aluno2 = input("Digite o nome do 2ª aluno: ")
nota_aluno2_primeira_nota = float(input("Digite a 1ªnota: "))
nota_aluno2_segunda_nota = float(input("Digite a 2ªnota: "))

nome_aluno3 = input("Digite o nome do 3ªaluno: ")
nota_aluno3_primeira_nota = float(input("Digite a 1ªnota: "))
nota_aluno3_segunda_nota = float(input("Digite a 2ªnota: "))

media_aluno1 = (nota_aluno1_primeira_nota + nota_aluno1_segunda_nota) / 2
media_aluno2 = (nota_aluno2_primeira_nota + nota_aluno2_segunda_nota) / 2
media_aluno3 = (nota_aluno3_primeira_nota + nota_aluno3_segunda_nota) / 2

notas_alunos = [media_aluno1, media_aluno2, media_aluno3]
for i in range(3):
    if notas_alunos[i] >= 7:
        print("APROVADO")
    else:
        print("REPROVADO")
print("A maior média foi de {:.2}".format(max(notas_alunos)))
print("A menor média foi de {:.2f}".format(min(notas_alunos)))


