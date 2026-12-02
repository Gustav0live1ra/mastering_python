from random import randint
n = (randint(1,10), randint(1,10), randint(1,10), randint(1,10), randint(1,10))
print('os valores sorteados foram: ', end='')
for c in n:
    print(c, end=' ')
print(f'''\no maior valor foi: {max(n)}
o menor valor foi: {min(n)}''')
