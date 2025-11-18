'USANDO O FOR'

''''''
'''s = 0
for c in range(0, 4):
    n = int(input('Digite um número: '))
    s += n
print('O somátório é de {}'.format(s))'''

'''import time
for c in range(10, 0, -1):
    print(c)
    time.sleep(1)
print('BUUMM')'''''


'''for c in range(2, 51, 2):
    print(c)'''''

'''s = 0
for c in range(1, 501, 2):
    if c % 3 == 0:
        s += c
print('O somátório é de {}'.format(s))'''''

'''num = int(input('Digite um número para ver sua tabuada: '))
for c in range(1,11):
    print(f'{num} x {c} = {num * c}')'''''

'''s = 0
for c in range(0, 6):
    num = int(input('Digite um número: '))
    if num % 2 == 0:
        s+=num
print('O somátório dos números pares é de {}'.format(s))'''''

'''num = int(input('Digite um número: '))
if num % 1 == 0 and num == num:
    print('É PRIMO')
else:
    print('NÃO É PRIMO')'''''

'''maiores = 0
menores = 0

for c in range(1,8):
    ano = int(input(f'Digite o ano da pessoa {c} pessoa: '))
    idade = 2025 - ano
    if idade < 18:
        menores += 1
    else:
        maiores += 1
print(f'O total de pessoas menores de idade é: {menores}')
print(f'O total de pessoas maiores de idade é: {maiores}')'''

maior_peso = 0
menor_peso = 0

''''for c in range(1, 6):
    peso = float(input(f'Digite o peso da {c} pessoa: '))
    if c == 1:
        maior_peso = peso
        menor_peso = peso
    else:
        if peso > maior_peso:
            maior_peso = peso
        if peso < menor_peso:
            menor_peso = peso
print(f'O maior peso é {maior_peso}')
print(f'O menor peso é {menor_peso}')'''

'''soma_idade = 0
maior_idade_homem = 0
for c in range(1, 5):
    nome = str(input(f'Digite o nome da {c}ª pessoa: '))
    idade = int(input(f'Digite a idade da {c}ª pessoa: '))
    sexo = str(input(f'Digite o sexo da {c}ª pessoa: ')).upper()
    soma_idade += idade
    if sexo == 'M':
        maior_idade_homem = idade
media_idade = idade / 4
print('A media de idade é {}'.format(media_idade))'''''

'''maior = 0
menor = 0

for c in range(1, 4):
    num = int(input('Digite um número: '))
    if c == 1:
        maior = num
        menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
print('O maior número é {}'.format(maior))
print('O menor número é {}'.format(menor))'''

'USANDO O WHILE'

'''n = 1
while n != 0:
    n = int(input('Digite um valor: '))
print('FIM')'''

'''n = 1
par = impar = 0
while n != 0:
    n = int(input('Digite um valor: '))
    if n != 0:
        if n % 2 == 0:
            par += 1
        else:
            impar += 1
print('Você digitou {} número pares e {} números ímpares'.format(par, impar))'''

sexo = ''
while sexo not in ['M', 'F']:
    sexo = str(input('Digite seu sexo [M / F]: ')).upper().strip()
    if sexo not in ['M', 'F']:
        print('incorreto, informe apena M ou F')
print(f'Seu sexo é {sexo}')



