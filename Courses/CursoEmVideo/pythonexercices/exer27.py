from random import randint
from time import sleep
n = randint(1,10)
e = int(input('tente adivinhar qual número de 1 a 10:'))
print('PROCESSANDO...\n')
sleep(2)
if e == n:
    print('parabéns, você acertou!!!')
else:
    print('você errou, o número certo era {}'.format(n))
