from math import sin, cos, tan, radians
a = float(input('digite um ângulo:'))
se = sin(radians(a))
co = cos(radians(a))
tan = tan(radians(a))
print('o seno corresponde a {:.2f}\no cos vale {:.2f}\ne a tan vale {:.2f}'.format(se, co, tan))
