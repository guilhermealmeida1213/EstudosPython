from datetime import date
atual = date.today().year
nasc = int(input('Ano de Nascimento: '))
idade = atual - nasc
print('O atleta tem {} anos.'.format(idade))
if idade <= 9:
    print('CATEGORIA: MIRIM')

elif idade >= 10 and idade <= 14:
    print('CATEGORIA: INFANTIL')

elif idade >= 15 and idade <= 19:
    print('CATEGORIA: JUNIOR')

elif idade >= 20 and idade < 25:
    print('CATEGORIA: SÊNIOR')
    
elif idade > 25 :
    print('CATEGORIA: MASTER')
