from time import sleep
from random import choice
print('Vamos jogar pedra papel e tesoura, está preparado?')
print('pedra...')
sleep(1)
print('papel...')
sleep(1)
print('tesoooo...')
sleep(1)
print('JÁ!')
p = 'pedra'
pa = 'papel'
t = 'tesoura'
pc = choice([p,pa,t])
us = str(input('você escolheu: ')).lower().strip()
print('eu escolhi {}'.format(pc))
if pc == us:
    print('\033[32mdeu empate, vamos dnv!')
elif pc != us:
    if pc == p and us == 'papel' or pc == pa and us == 'tesoura' or pc == t and us == 'pedra':
        print('\033[33mPerdi, que saco')
    elif pc == p and us == 'tesoura' or pc == pa and us == 'pedra' or pc == t and us == 'papel':
        print('\033[35mGanhei, você é bucha XD')
    else:
        print('\033[31mque isso mermão, quer trapacear é? joga direito :v')
