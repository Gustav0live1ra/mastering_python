from random import randint
from time import sleep
contador_de_vitorias = 0
print('=+'*20, '\033[36mJOGO DO PAR OU ÍMPAR\033[m', '+='*20)
while True:
    jogador = int(input('escolha um número(1 a 10): '))
    escolha = str(input('Par ou impar?[P/I] ')).lower().strip()[0]
    pc = randint(0, 10)
    soma = jogador + pc
    if soma % 2 == 0:
        if escolha in 'Ii':
            print(f'''O pc escolheu {pc}. totalizando {soma} ---> deu par...
            \033[31mGAME OVER\033[m\n''')
            break
        elif escolha in 'Pp':
            print(f'''Você escolheu {jogador} e o pc escolheu {pc}. totalizando {soma}... DEU PAR!
            \033[32mYOU WIN\033[m.\n''')
            contador_de_vitorias += 1
            sleep(1)
        else:
            print('digite apenas par ou impar.')
    elif soma % 2 != 0:
        if escolha in 'Pp':
            print(f'''o pc escolheu {pc}. Totalizando {soma} ---> deu Ímpar...
            \033[31mGAME OVER\033[m\n''')
            break
        elif escolha in 'Ii':
            print(f'''Você escolheu {jogador} e o pc {pc}. totalizando {soma}... DEU ÍMPAR!
            \033[32mYOU WIN\033[m.\n''')
            contador_de_vitorias += 1
            sleep(1)
        else:
            print('digite apenas par ou impar.')
    print('vamos jogar novamente!')
print(f'Você venceu o pc {contador_de_vitorias} vezes, parabéns!')
