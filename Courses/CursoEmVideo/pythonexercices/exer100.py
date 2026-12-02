from random import randint
nsort= []
def sorteio():
    print('sorteando valores:', end=' ')
    for c in range(1,6):
        c = randint(1,10)
        print(f'{c}', end=' ')
        nsort.append(c)
    print('PRONTO!')


def soma_par(list):
    #lista recebe n para cada n que, na lista, for par.
    list = [n for n in list if n % 2 == 0]
    soma = sum(list)
    print(f'somando os valores pares sorteados {list}, temos {soma}')
    list.clear()


sorteio()
soma_par(nsort)

