from time import sleep
from random import randint
l = []
l_jogos=[0,0,0,0,0,0]
print('=-'*30)
print(' '*18, 'Jogue na mega cena')
print('=-'*30)
jogos = int(input('Quantos jogos você quer q eu sorteie? '))
print(' '*5, f'...sorteando {jogos} jogos...')
cont = 0
while cont < jogos:
    for pos in range(0, len(l_jogos)):
            n = randint(1,60)
            if n in l_jogos:
                while n in l_jogos:
                    n = randint(1,60)
            if n not in l_jogos:
                    l_jogos[pos] = n
    l_jogos.sort()
    l.append(l_jogos)
    l_jogos = [0,0,0,0,0,0]
    cont+=1
for pos in range(0, len(l)):
    print(f'Jogo {pos + 1}: {l[pos]}')
    sleep(1)
