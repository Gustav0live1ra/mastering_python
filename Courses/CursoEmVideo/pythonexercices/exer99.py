from random import randint
from time import sleep
def maior(list):
    print('-='*20)
    print('analisando os valores passados...')
    for n in list:
        print(f'{n}', end=' ')
    print(f'foram informados {len(list)} valores.')
    m = int()
    for pos, n in enumerate(list):
        if pos == 0:
            m = n
        elif n > m:
            m = n
    print(f'o maior valor sorteado foi {m}.')


# main code
cont = int(input('quantas vezes você quer q eu sortei um número: '))
lista = []
for c in range(0, cont):
    c = randint(-1000,1000)
    print('sorteei um número.')
    lista.append(c)
    sleep(0.2)
maior(lista)
lista.clear()



