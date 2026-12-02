soma = 0
mais_barato = 999999999
n_maisbarato = ' '
print('= + '*12, 'Bem vindo ao caixa', '+ = '*12)
print('digite abaixo os produtos e seus respectivos valores(a cada 50R$ em compras você ganha um bilhete da sorte).\n')
while True:
    nome = str(input('nome do produto: ')).strip()
    p = float(input('preço do produto: R$'))
    soma += p
    if p < mais_barato:
        mais_barato = p
        n_maisbarato = nome
    escolha = ' '
    while escolha not in 'SN':
        escolha = str(input('quer adicionar mais produtos?[S/N] ')).upper().strip()[0]
    if escolha == 'N':
        break
print(f'''Total a ser pago: {soma:.2f}R$
Você adquiriu ao todo {soma // 50} bilhete(s) da sorte!!
O produto mais barato adquirido foi {n_maisbarato}, que custou apenas: {mais_barato:.2f}R$''')
