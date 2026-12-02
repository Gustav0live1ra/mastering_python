fra = str(input('digite uma frase:')).strip().upper()
pala = fra.split()
j = ''.join(pala)
inverso = ''
for letra in range(len(j) - 1, -1, -1):
    inverso += j[letra]
print('a frase é {} e seu inverso é {}'.format(j ,inverso))
if inverso == j:
    print('essa frase é um políndromo')
else:
    print('essa frase não é um políndromo')
