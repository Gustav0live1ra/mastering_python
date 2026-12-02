'''n1 = float(input('medida do cateto oposto:'))
n2 = float(input('medida do cateto adjacente:'))
print('a hipotenusa vai medir {:.2f}'.format((n1**2 + n2**2)**(0.5)))'''

from math import hypot
n1 = float(input('cateto oposto:'))
n2 = float(input('cateto adjacente:'))
print('a medida da hipotenusa é {:.2f}'.format(hypot(n1, n2)))
