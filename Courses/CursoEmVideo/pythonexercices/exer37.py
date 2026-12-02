n1 = float(input('digite um número: '))
n2 = float(input('digite outro número: '))
if n1 > n2 :
    print('o primeiro número é maior que o primeiro, com uma diferença entre eles de {}'.format(n1 - n2))
elif n2 > n1 :
    print('o segundo número é maior que o primeiro, com uma diferença entre eles de {}'.format(n2 - n1))
else:
    print('os dois valores são iguais')
print('tenha um bom dia!')