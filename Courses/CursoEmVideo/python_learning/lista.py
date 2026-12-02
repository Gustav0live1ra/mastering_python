#n = ['macarrão', 'alface', 5, 2, 4, 6]
#n.insert(1, 'CEBOLA')
#n[2] = 'tomate'
#n.sort(reverse=True)
#if len(n) >= 5 and 5 in n:
#   del n[5]
  # n.remove('tomate')
   #n.pop()
#print(n)
#print(f'essa lista contém {len(n)} elementos.')


lista = []
while True:
    lista.append(int(input('digite um número: ')))
    conti = str(input('quer continuar? [S/N] ')).lower().strip()[0]
    if conti == 'n':
        break
for pos, v in enumerate(lista):
    print(f'na posição {pos + 1} encontrei o valor {v}')
lista.sort()
print(f'os números digitados postos em ordem crescente:\n{lista}')
