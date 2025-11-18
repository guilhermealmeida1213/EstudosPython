nome = str(input('Qual é seu nome? '))
if nome == 'Ana Julia':
    print('Que nome maravilhoso!')
elif nome == 'Miguel' or nome == 'Júlia' or nome == 'Guilherme':
    print('Seu nome é bem popular no Brasil')
elif nome == 'Gerival' or nome == 'Mesquita' or nome == 'Maquiavel':
    print('Seu nome é raro no Brasil')
else:
    print('Seu nome é bem normal...')
print('Tenha um bom dia {}'.format(nome))
