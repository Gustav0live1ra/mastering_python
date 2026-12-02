'''n = int(input('digite um número para ver seu fatorial: '))
c = n
f = 1
print('calculando... \n{}! = '.format(n),end='')
while c > 0:
    print('{}'.format(c) , end='')
    print(' x ' if c > 1 else ' = ', end='')
    f *= c
    c -= 1
print('{}'.format(f), end='')'''

n = int(input('digite um número para ver seu fatorial: '))
c = n
f = 1
for c in range(n, 0, -1):
    print('{}'.format(c), end='')
    print(' x ' if c > 1 else ' = ', end='')
    f *= c
    c -= 1
print('{}'.format(f))
