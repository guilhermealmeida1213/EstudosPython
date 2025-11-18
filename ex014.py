n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
if n1 > n2:
    print('O primeiro valor é maior, pois {} é maior que {}'.format(n1, n2))
elif n1 < n2:
    print('O segundo valor é maior, pois {} é maior que {}'.format(n2, n1))
elif n1 == n2:
    print('Não existe valor maior, os dois números são iguais!')