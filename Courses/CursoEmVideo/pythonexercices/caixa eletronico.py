print('='*12, 'BANCO PPLAC', '='*12)
print('')
valor = float(input('qual valor você quer sacar: R$'))
notas_100 = notas_50 = notas_10 = notas_1 = 0
while True:
    if valor // 100 > 0:
        notas_100 +=1
        valor -= 100
    else:
        if valor // 50 > 0:
            notas_50 += 1
            valor -= 50
        else:
            if valor // 10 > 0:
                notas_10 +=1
                valor -= 10
            else:
                if valor // 1 > 0:
                    notas_1 +=1
                    valor -= 1
                else:
                    break
if notas_100 > 0:
    print(F'TOTAL DE {notas_100} CÉDULAS DE 100 R$')
if notas_50 > 0:
    print(f'TOTAL DE {notas_50} CÉDULAS DE 50 R$')
if notas_10 > 0:
    print(f'TOTAL DE {notas_10} CÉDULAS DE 10 R$')
if notas_1 > 0:
    print(f'TOTAL DE {notas_1} CÉDULAS DE 1 R$')

