pratos = []
while True:
    print('===== CARDÁPIO DO RESTAURANTE =====')
    print('1 - Cadastrar prato')
    print('2 - Listar pratos')
    print('3 - Apagar prato')
    print('4 - Sair')
    print('===================================')
    opcao = int(input('Informe a opção desejada: '))
    if opcao == 1:
        nome_prato = input('Qual o nome do prato desejado? ')
        valor_prato = float(input('Qual o valor dele? '))
        pratos.append([nome_prato, valor_prato])
        print('Prato cadastrado com sucesso!')
    elif opcao == 2:
        for i in range(len(pratos)):
            if not pratos:
                print('Nenhum prato cadastrado')
            else:
                print(f'{i+1} - {pratos[i][0]} R${pratos[i][1]:.2f}')
    elif opcao == 3:
        apagar_prato = int(input('Digite o número do prato que você deseja apagar: '))
        indice = apagar_prato - 1
        if 0 <= indice < len(pratos):
            pratos.pop(indice)
            print('Prato removido com sucesso!')
        else:
            print('Opção inválida!')
    elif opcao == 4:
        print('Saindo do sistema...')
        break
    else:
        print('Opção inválida! Escolha entre 1 e 4.')

