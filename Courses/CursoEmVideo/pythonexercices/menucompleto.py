from time import sleep
n_escolhido = 0
n1 = float(input('primeiro valor: '))
n2 = float(input('segundo valor: '))
while not n_escolhido == 5:
    print('\n[ 1 ] somar\n[ 2 ] multiplicar\n[ 3 ] maior\n[ 4 ] substituir números\n[ 5 ] encerrar programa')
    print('')
    n_escolhido = int(input('O que você quer fazer? (escolha um dos números acima)\n'))
    if n_escolhido == 1:
        print('a soma entre {} + {} é igual a {}'.format(n1,n2,n1 + n2))
        sleep(1.5)
    elif n_escolhido == 2:
        print('{} x {} é igual a {}'.format(n1, n2, n1*n2))
        sleep(1.5)
    elif n_escolhido == 3:
        if n1 > n2:
            print('o maior entre eles é o {}'.format(n1))
            sleep(1.5)
        elif n2 > n1:
            print('o maior entre eles é o {}'.format(n2))
            sleep(1.5)
        else:
            print('ambos tem o mesmo valor, digite valores diferentes entre si se quiser saber qual o maior.')
            sleep(1)
            n1 = float(input('1° valor: '))
            n2 = float(input('2° valor: '))
    elif n_escolhido == 4:
        print('digite abaixo os novos valores')
        sleep(1)
        n1 = float(input('1° : '))
        n2 = float(input('2° : '))
    elif n_escolhido == 5:
        print('finalizando...')
        sleep(2)
    else:
        print('opcão inválida, por favor escolha de 1 a 5.')




