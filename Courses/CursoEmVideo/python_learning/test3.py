'''n = 1
p = i = 0
while n !=0:
    n = int(input('digite um valor: '))
    if n % 2 ==0:
        p += 1
    else:
        i += 1
print('foram digitados {} números pares e {} impares'.format(p,i))
print('fim')'''

from random import randint
from time import sleep
while True:
    c = randint(0, 10)
    print(c)
    sleep(0.5)