a = float(input('primeiro segmento'))
b = float(input('segundo segmento'))
c = float(input('terceiro segmento'))
if a < (b+c) and b < (c+a) and c < (a+b):
    print('os segmentos podem formar um triângulo ',end='')
    if a == b == c:
        print('Equilátero')
    elif a != b != c !=a:
        print('Escaleno')
    else:
        print('Isósceles')
else:
    print('os segmentos não podem formar um triângulo')
