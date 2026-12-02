s = 0
cont = 0
for c in range(1,7):
    n = int(input('digite um número inteiro:'))
    if n % 2 == 0:
        s += n
        cont += 1
if cont == 1 :
    print('você digitou apenas um número par: {}'.format(s))
elif cont == 0:
    print('você não digitou nenhum número par.')
else:
    print('você digitou {} números pares, e a soma entre eles é {}'.format(cont, s))

