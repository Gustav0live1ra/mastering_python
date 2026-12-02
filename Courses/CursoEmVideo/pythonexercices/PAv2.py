pt = int(input('primeiro termo: '))
razao = int(input('razão: '))
decimo = pt + (10 - 1) * razao
c = pt
while c != decimo + razao:
    print(c, end='')
    print(' -> ' if c < decimo else '', end='')
    c += razao
