print("========== FATIAMENTE DE PALAVRAS ==========")
print('''Para o fatiamento é necessário entender que todo o primeiro caractér começa pelo 0.
Exemplo: GUILHERME - G=0 ; U=1 ; I =2
Agora precisamos ver como é a característica de uma string, ela é formada por [inicio, fim e passo(qnts vezes vai pular)]''')
print("\n")
print("Confira agora alguns exercicios:")
print("\n")
print('''1-Dada a string:

Mostre só "Pyt"
Mostre só "hon"
Mostre a palavra ao contrário.

palavra = "Python"
print(palavra[:3])
print(palavra[3:])
print(palavra[::-1])

2-Dada a string:

texto = "Aprender"

Mostre só a primeira letra.
Mostre só a última letra.
Mostre só "pren".

texto = "Aprender"

print(texto[0])
print(texto[-1])
print(texto[1:5])


3-Dada a lista:

numeros = [1, 2, 3, 4, 5, 6]

Mostre só [1, 2, 3].
Mostre só [4, 5, 6].
Mostre a lista invertida.

numeros = [1, 2, 3, 4, 5, 6]
print(numeros[:3])
print(numeros[3:])
print(numeros[::-1])


4-Dada a lista:

frutas = ["maçã", "banana", "uva", "pera"]

Mostre só "banana" e "uva".
Mostre só "maçã" e "pera".
Inverta a lista.

frutas = ["maçã", "banana", "uva", "pera"]
print(frutas[1:3])
print(frutas[0::3])
print(frutas[::-1])


5-Dada a string "Pythonista":

Mostre "Pyt" (primeiros 3 caracteres)
Mostre "sta" (últimos 3 caracteres)
Mostre "yhn" (pegando um caractere sim, outro não, do meio da palavra)
Inverta a string e mostre apenas os 5 primeiros caracteres do inverso]

texto = "Pythonista"
print(texto[:3])
print(texto[-3:])
print(texto[1:6:2])
print(texto[::-1][:5])


6- Dada a string "Aprender Python":

Mostre "Python" usando fatiamento
Mostre "Aprender" usando fatiamento
Mostre "AedPytn" (pegando de 2 em 2 caracteres, começando do início)

texto = "Aprender Python"
print(texto[9:])
print(texto[:8])
print(texto[0::2])


7- Dada a lista:

numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90]


Mostre apenas os números em índices pares

Mostre apenas os números em índices ímpares

Inverta a lista e mostre apenas os 3 primeiros elementos do inverso

Mostre do índice 2 ao 7, pulando de 2 em 2

numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90]
print(numeros[0::2])
print(numeros[1::2])
print(numeros[::-1][:3])
print(numeros[2:8:2])''')