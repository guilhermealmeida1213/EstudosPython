matriz = []
for i in range(4):
    linha = []
    for j in range(4):
        valor = int(input(f'Digite o valor da [{i}][{j}]: '))
        linha.append(valor)
    matriz.append(linha)
print('\nMatrix 4x4:')
for i in range(4):
    for j in range(4):
        print(matriz[i][j], end= ' ')
    print()
dp = 0
ds = 0
for i in range(4):
    for j in range(4):
        if i == j:
            dp = dp + matriz[i][j]
        if i + j == 3:
            ds = ds + matriz[i][j]
print('Soma da diagonal pricipal:',dp)
print('Soma da diagonal secundária:',ds)