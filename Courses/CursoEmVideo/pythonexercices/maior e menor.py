maior = 0
menor = 999999
for c in range(1, 6):
    peso = float(input('O peso da {}° pessoa: '.format(c)))
    if peso > maior:
            maior = peso
    if peso < menor:
            menor = peso
print('o maior peso lido foi {}kg'.format(maior))
print('o menor peso lido foi {}kg'.format(menor))
