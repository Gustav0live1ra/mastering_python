def fatorial(num=1, show=False):
    f = 1
    for c in range(num, 0, -1):
        f *= c
        if show == True:
            if c > 1:            
                print(f'{c} x ', end='')
            else:
                print('1 = ',end='')
    return f


n = int(input('fatorial de qual número? '))
e = str(input('mostrar calculo na tela? [S/N] ')).upper()
if e == 'S':
    e = True
print(fatorial(n,show=e))
