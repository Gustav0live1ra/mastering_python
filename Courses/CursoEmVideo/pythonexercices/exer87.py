matrizv2 = [[0,0,0], [0,0,0], [0,0,0]]
soma_pares = soma_3coluna = maior = 0
for l in range(0,3):
    for c in range(0,3):
        matrizv2[l][c] = int(input(f'digite um valor para a posição [{l}, {c}]: '))
        if c == 2:
            soma_3coluna += matrizv2[l][c]
        if l == 1 and c == 0 or matrizv2[l][c] > maior:
            maior = matrizv2[1][c]
for l in matrizv2:
    for ele in l:
        print(f'[  {ele}  ]', end='')
        if ele % 2 == 0:
            soma_pares += ele
    print()
print(f'a soma dos valores pares digitados é {soma_pares}')
print(f'a soma dos elementos da terceira coluna: {soma_3coluna}')
print(f'o maior número da segunda linha é {maior}')
