lista1= []
pares= []
impares= []
while True:
    lista1.append(int(input('digite um número: ')))
    resposta = str(input('quer continuar[S/N]? ')).strip()[0]
    if resposta in 'Nn':
        break
for c in lista1:
    if c % 2 == 0:
        pares.append(c)
    else:
        impares.append(c)
print(f'''a lista dos valores digitados é: {lista1}
a lista dos valores pares é: {pares} 
a lista dos valores impares é: {impares}''')