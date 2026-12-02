matriz = [[0,0,0],
         [0,0,0],
         [0,0,0]]
for linha in range(0,3):
    for coluna in range(0,3):
        matriz[linha][coluna] = int(input(f'digite um valor para a posição [{linha}, {coluna}]: '))
for l in matriz:
    for elemento in l:
        print(f'[ {elemento} ]',end='')
    print()
