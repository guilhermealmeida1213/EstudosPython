print("===== CADASTRO DE PESSOAS =====")
print("Cadastro de no max e min pessoas = 3")
nome1 = input("Qual é o nome da 1ª pessoa? ")
idade1 = int(input("Qual a idade da 1ºpessoa? "))
renda1 = float(input("Qual a renda da 1ª pessoa? "))

nome2 = input("Qual é o nome da 2ª pessoa? ")
idade2 = int(input("Qual a idade da 2ºpessoa? "))
renda2 = float(input("Qual a renda da 2ª pessoa? "))

nome3 = input("Qual é o nome da 3ª pessoa? ")
idade3 = int(input("Qual a idade da 3ºpessoa? "))
renda3 = float(input("Qual a renda da 3ª pessoa? "))

nomes_cadastrados = [nome1, nome2, nome3]
rendas = [renda1, renda2, renda3]

media_idade = (idade1 + idade2 + idade3) / len(nomes_cadastrados)

print('Foram cadastradas', len(nomes_cadastrados), 'pessoas')
print("A média de idade é de {:2f}".format(media_idade))
print("A maior renda cadastrada foi de R$ {:.2f}".format(max(rendas)))
print("A menor renda cadastrada foi de R$ {:.2f}".format(min(rendas)))