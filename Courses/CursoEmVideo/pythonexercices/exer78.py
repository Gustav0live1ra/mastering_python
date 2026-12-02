n = []
maior=0
menor=0
for c in range(0,5):
    n.append(int(input(f'digite um número para a posição {c}: ')))
    if c == 0:
        maior = menor = n[c]
    else:
        if n[c] > maior:
            maior = n[c]
        if n[c] < menor:
            menor = n[c]
print('=='*20)
print(f'você digitou os valores: {n}')
print(f'o maior valor foi {maior} nas posições ', end='')
for pos, num in enumerate(n):
    if num == maior:
        print(f'{pos}...', end='')
print(f'\no menor valor foi {menor} nas posições ', end='')
for pos, num in enumerate(n):
    if num == menor:
        print(f'{pos}...', end='')

