while True:
    print('========== MENU ==========')
    print('1 - Ver matricula')
    print('2 - Ver boletim')
    print('3 - Ver dicionário')
    print('4 - Sair do programa')
    opcao = int(input('Digite a opção desejada: '))
    if opcao == 1:
        nomes = ['Maria', 'Alberto', 'Guilherme', 'Miguel', 'Roberto']
        novonome = int(input('Deseja matricular alguém novo? Pressione 1-Sim ou 2-Não: '))
        if novonome == 1:
            nome = input('Digite o novo nome: ')
            nomes.append(nome)
            print(nomes)
        if novonome == 2:
            print('Atualmente os nomes matriculados nesse ano são: ')
            print(nomes)
        if opcao != 1 or 2:
            print('Digite apenas 1 ou 2')
    elif opcao == 2:
        notas = input('Qual pessoa você quer ver a notas? ')
        n1 = float(input('Digite a 1ª nota dessa pessoa: '))
        n2 = float(input('Digite a 2ª nota dessa pessoa: '))
        n3 = float(input('Digite a 3ª nota dessa pessoa: '))
        n4 = float(input('Digite a 4ª nota dessa pessoa: '))
        n5 = float(input('Digite a 5ª nota dessa pessoa: '))
        media = (n1 + n2 + n3 + n4 + n5) / 5
        if media >= 5:
            print('A média dessa pessoa foi de: ',media)
            print('APROVADO!')
        else:
            print('A média dessa pessoa foi de: ', media)
            print('REPROVADO')
    elif opcao == 4:
        print('Ecerrando...')