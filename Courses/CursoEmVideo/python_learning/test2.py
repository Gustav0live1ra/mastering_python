from random import choice
from time import sleep
print('Seja bem-vindo a roleta russa de corte de cabelo............\nAs opcões são moicano, surfista, buzzcut e low fade.')
s = str(input('Deseja tentar a sorte?(responda com sim ou não)')).strip().lower()
e = choice(['moicano','surfista','buzzcut','low fade','careca'])
if s == ('sim'):
    print('sorteando...')
    sleep(2)
    print('você terá q fazer o corte {}'.format(e))
else:
    print('seu frango')
