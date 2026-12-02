extenso = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte')
while True:
    n = int(input('digite um número entre 0 e 20: '))
    while not 0 <= n <= 20:
        print('tente novamente. ', end='')
        n = int(input('digite um número de 0 a 20: '))
    print(f'você digitou o número {extenso[n]}')
    continuar = '.'
    while continuar not in 'SN':
        continuar = str(input('deseja continuar? [S/N] ')).upper().strip()[0]
    if continuar == 'N':
        break
print('fim do programa')