a = float(input('primeiro segmento'))
b = float(input('segundo segmento'))
c = float(input('terceiro segmento'))
if a < (b + c) and b < (c + a) and c < (b + a):
    print('os segmentos acima PODEM formar um triangulo')
else:
    print('os segmentos acima NÃO PODEM formar um triangulo')
