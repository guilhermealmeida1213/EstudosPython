print('======= LOJAS RPGRAFICS =======')
preço = float(input('Preço das compras: R$'))
print('''FORMAS DE PAGAMENTO')
[ 1 ] á vista dinheiro/cheque')
[ 2 ] á vista cartão')
[ 3 ] 2x no cartão')
[ 4 ] 3x ou mais no cartão''')
opção = float(input('Qual é a opção? '))
if opção == 1:
    total = preço - (10 /100 * preço)
    print('Sua compra de {} vai custar {} no final'.format(preço, total))
elif opção == 2:
     total = preço - (5 / 100 * preço)
     print('Sua compra de {} vai custar {} no final'.format(preço, total))
elif opção == 3:
    total = preço
    parcela = total / 2
    print('Sua compra será parcela em 2x de R${:.2f} SEM JUROS'.format(parcela))
elif opção == 4:
    total = preço + (preço * 20 /100)
    totparc = int(input('Quantas parcelas? '))
    parcela = total / totparc
    print('Sua compra será parcelada em {}x de R${:.2f} COM JUROS'.format(totparc, parcela))
else:
    total = preço
    print('OPÇÃO IVÁLIDA de pagamento. Tente novamento')
print('Sua compra de R${:.2f} vai custar R${:.2f} no final'.format(preço, total))
