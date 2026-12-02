from time import sleep
from random import randint
dicio = {}
lista = []
print(f'{'jogo de dados':^50}')
for c in range(0,4):
    dicio['nome'] = str(input('nome do jogador: '))
    print(f'sorteando o valor do {dicio["nome"]}...')
    sleep(1)
    dicio['sort'] = randint(1,6)
    print(f'{dicio['nome']} tirou o valor {dicio["sort"]}')
    lista.append(dicio.copy())
    dicio.clear()
dict = sorted(lista, key=lambda x: x['sort'], reverse=True)
print('-='*30)
print('== RANKING DOS JOGADORES ==')
for i, v in enumerate(dict):
    print(f'{i+1}º lugar: {v["nome"]} com {v["sort"]}.')
    sleep(1)
