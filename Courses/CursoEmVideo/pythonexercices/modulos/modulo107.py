def metade(n):
    print(f'A metade de {moeda(n)} é:', end='')
    n /= 2
    print(f'\t{moeda(n)}')
    

def dobro(num):
    print(f'O dobro de {moeda(num)} é:', end='')
    num *= 2
    print(f'\t{moeda(num)}')


def porcent(n):
    perg = str(input('Quer brincar com esse valor? [S/N] ')).strip().upper()[0]
    if perg == 'S':
        while True:
            resp = str(input('Quer aumentar ou diminuir esse valor? [+/-] '))
            while resp not in '+-':
                print('\033[31m!!! digite apenas + ou - !!!\033[m')
                resp = str(input('Quer aumentar ou diminuir esse valor? [+/-] '))
            if resp == '+':
                p = float(input('Quanto % você quer aumentar? '))
                n += (n * p / 100)
                print(f'Aumentando {p}% temos:\t{moeda(n)}')
            else:
                p = float(input('Quantos % quer descontar do valor? '))
                n -= (n * p / 100)
                print(f'diminuindo {p}% temos:\t{moeda(n)}')
            c = str(input('quer continuar? ')).upper().strip()[0]
            if c == 'N':
                break
    print('--'*20)
    print(f'\t{moeda(n)} é o valor final.')


def moeda(n):
    n = (f'R${n:.2f}')
    if '.' in n:
        n = n.replace('.', ',')  
    return n


def resumo(p):
    print('--'*20)
    dobro(p)
    metade(p)
    print('--'*20)
    porcent(p)


def is_float(value):
    try:
        float(value)
        return True
    except ValueError:
        return False


def leiadinheiro(msg):
    d = input(msg)
    while True:
        if ',' in d:
            d = d.replace(',','.')
        if is_float(d) == True:
            d = float(d)
            break
        if d.isnumeric() == False:
            print('\033[31mErro! Por favor digite um preço válido.\033[m')
            d = input(msg)
        elif d.isnumeric():
            d = int(d)
            break

    return d

