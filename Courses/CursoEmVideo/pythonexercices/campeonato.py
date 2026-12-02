#sorteio do chaveamento da semifinal
from random import shuffle
from time import sleep
t_1 = str(input('nome do time 1: ')).upper().strip()
t_2 = str(input('nome do time 2: ')).upper().strip()
t_3 = str(input('nome do time 3: ')).upper().strip()
t_4 = str(input('nome do time 4: ')).upper().strip()
lista = [t_1,t_2,t_3,t_4]
shuffle(lista)
print('a ordem de enfretamento dos times será:\n',' x '.join(lista[:2]))
print('',' x '.join(lista[2:]))
sleep(3)
print('')
print('Agora só jogar e ver quem é o time vencedor.\nApós isso, preencha os dados abaixo para ver quem é o ganhador\n')

#contagem e avaliação dos placares de cada um

t_vencedor = str(input('qual o time vencedor: ')).strip().upper()
mortes = 99999999
nome_do_jogador = ''
saldo_de_mortes = 0
for c in range(1,4):
    nj = str(input('qual o nome do {}° jogador: '.format(c)))
    nm = int(input('qual foi o número de mortes totais desse jogador: '.format(c)))
    nk = int(input('número de kills totais desse jogador: '.format(c)))
    if c == 1:
        mortes = nm
        nome_do_jogador = nj
        if nk // 4 > 0:
            saldo_de_mortes = nm - (nk // 4)
    elif nm < mortes:
        mortes = nm
        nome_do_jogador = nj
        if saldo_de_mortes > nm - nk // 4:
            saldo_de_mortes = nm - nk //4
print('analisando...')
sleep(1.5)
print('o jogador mais consistente do time {} foi o jogador \033[32m{}\033[m, com um saldo de apenas \033[31m{} mortes\033[m no geral'.format(t_vencedor, nome_do_jogador, saldo_de_mortes))

