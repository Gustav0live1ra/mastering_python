lista=[[], []]
for c in range(1,8):
    num = int(input('numero: '))
    if num%2==0:
        lista[0].append(num)
    else:
        lista[1].append(num)
lista[0].sort()
lista[1].sort()
print(f'''os valores pares digitados foram: {lista[0]}
os valores impares digitados foram: {lista[1]}''')