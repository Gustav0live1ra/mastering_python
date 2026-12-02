cont =  0
n = int(input('digite um número: '))
for c in range (1, n + 1):
    if n % c == 0:
        print('\033[32m', c, end=' ')
        cont += 1
    else:
        print('\033[38m', c, end=' ')
print('\n\033[mo número {} foi divisível {} vez(es)'.format(n, cont))
if cont == 2:
    print('esse número É primo')
else:
    print('esse número NÃO É primo')


