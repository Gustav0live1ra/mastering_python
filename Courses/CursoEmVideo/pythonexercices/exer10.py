l = float(input('Largura da parede:'))
a = float(input('Altura da parede:'))
area = l+a
print('Sua parede tem dimensão {:.1f}X{:.1f} m e sua área é de {:.1f}m²'.format(l, a, area))
print('Para pintar essa parede você vai precisar de {:.0f}L de tinta'.format(area/2))