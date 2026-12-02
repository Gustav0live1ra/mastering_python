from random import randint
from time import sleep
qnt_de_palpites = 1
print('\033[32m=-'*12, 'Jogo de adivinhação', '=-'*12)
pc = randint(1,100)
jogador = int(input('\033[m\nO pc escolheu um número de 1 a 100, tente adivinhar que número é esse:  '))
while jogador != pc:
    if jogador < pc:
        jogador = int(input('mais... Tente novamente:\n'))
    elif jogador > pc:
        jogador = int(input('menos... Tente novamente:\n'))
    qnt_de_palpites +=1
print('parabéns, você acertou, o pc realmente escolheu o número \033[32m{}'.format(pc))
sleep(2)
print('\033[mMasss... você precisa ter acertado em menos de 10 tentativas para vencer de fato.')
sleep(2.5)
print('analisando a quantidade de tentativas...')
sleep(2.5)
if qnt_de_palpites < 10:
    print('\033[32mVOCÊ GANHOU!!! Com um total de apenas {} tentativas'.format(qnt_de_palpites))
else:
    print('\033[31mNão foi dessa vez... Você acertou mas com total de {} tentativas. Talvez da próxima!'.format(qnt_de_palpites))
