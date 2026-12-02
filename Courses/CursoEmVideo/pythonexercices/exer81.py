lista = []
while True:
    valor = int(input('digite um valor(valor negativo para parar): '))
    if valor < 0:
        break
    else:
        lista.append(valor)
print(f'você digitou {len(lista)} valores')
lista.sort(reverse=True)
print(f'os valores digitados em ordem decrescente são: {lista}')
if 5 in lista:
    print('o valor 5 foi encontrado na lista!')
else:
    print('o valor 5 não foi encontrado na lista!')