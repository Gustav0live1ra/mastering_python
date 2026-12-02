def l():
    print('-='*30)


def area(c,l):
    print(f'A área de um terreno {c}x{l} é de {c*l}m².')


l()
print(f'{"CONTROLE DE TERRENOS":^60}')
l()
print()
area(c=float(input('Comprimento do terreno:(m) ')), l=float(input('Largura do terreno:(m) ')))
