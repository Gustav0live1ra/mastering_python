listao = []
nomepeso = []
maior = menor = 0
while True:
    nomepeso.append(str(input('nome: ')))
    nomepeso.append(float(input('peso: ')))
    if len(listao) == 0:
        maior = menor = nomepeso[1]
    else:
        if nomepeso[1] > maior:
            maior = nomepeso[1]
        if nomepeso[1] < menor:
            menor = nomepeso[1]
    listao.append(nomepeso[:])
    nomepeso.clear()
    resp = str(input('quer continuar? [S/N] ')).strip()[0]
    if resp in 'Nn':
        break
print(f'o total de pessoas cadastradas foi {len(listao)}')
print(f'o maior peso registrado foi {maior} KG. Peso de ', end='')
for l in listao:
    if l[1] == maior:
        print(f'[{l[0]}] ', end='')
print(f'\no menor peso registrado foi {menor} KG. Peso de ', end='')
for l in listao:
    if l[1] == menor:
        print(f'[{l[0]}] ', end='')
