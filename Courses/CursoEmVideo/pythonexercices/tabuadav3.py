n = 1
while True:
    n = 1
    valor = int(input('quer ver a tabuada de qual valor?(digite um valor negativo para parar) '))
    if valor < 0:
        print('='*12, 'PROGRAMA FINALIZADO', '='*12)
        break
    while n <= 10:
        print(f'{valor} x {n} = {valor * n}')
        n += 1
