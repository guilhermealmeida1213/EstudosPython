a = []
b = []
for i in range(10):
    valor = int(input(f'Digite o valor da posição {i+1}: '))
    a.append(valor)
print('\nValores do vetor A:')
for i in range(10):
    print(a[i])
for i in range(10):
    if (i+1) % 2 == 0:
        b.append(a[i] * 2)
    else:
        b.append([i] * 3)
print('\nValores do vetor B:')
for i in range(10):
    print(b[i])