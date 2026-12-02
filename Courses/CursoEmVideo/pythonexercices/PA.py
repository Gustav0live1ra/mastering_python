pt = int(input('primeiro termo: '))
razao = int(input('razão: '))
decimo = pt + (10-1) * razao
for c in range(pt , decimo + razao, razao):
    print(c, end=' --> ')
print('acabou')
