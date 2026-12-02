#pares = []
tupla = (int(input('digite um número: ')), int(input('digite outro número: ')),
int(input('digite mais um número: ')), int(input('digite o último número: ')))
print(f'''você digitou os números: {tupla}
o número 9 apareceu {tupla.count(9)} vezes''')
if 3 in tupla:
    print(f'o primeiro valor 3 apareceu na {tupla.index(3)+1}° posição')
#for c in tupla:
    #if c % 2 == 0:
     #   pares.append(c)
#print(f'os números pares digitados foram: {pares}')
print('os números pares digitados foram: ', end='')
for c in tupla:
    if c % 2 == 0:
        print(c, end=' ')
