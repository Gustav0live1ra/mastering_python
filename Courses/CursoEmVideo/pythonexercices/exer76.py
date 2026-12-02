tupla = ('Lápis', 1.99, 'borracha', 1.00, 'caderno', 25.00, 'estojo', 10.00,
         'apontador', 2.50, 'régua', 5.00, 'mochila', 120.35, 'canetas', 22.00,
         'livros', 33.50)
print(f'{"LISTAGEM DE PREÇOS":^110}')
for pos_item in range(0, len(tupla)):
    if pos_item % 2 == 0:
        print(f'{tupla[pos_item]:.<30}', end='')
    else:
        print(f'R$ {tupla[pos_item]:>7.2f}')
