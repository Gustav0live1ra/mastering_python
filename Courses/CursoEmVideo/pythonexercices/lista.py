lista = []
mais_velho = cont_idade = cont = 0
n = ''
while True:
    nome = str(input('digite o nome da pessoa(sair para o programa): ')).lower().strip()
    if nome == 'sair':
        break
    lista.append(nome)
    idade = int(input('digite a idade: '))
    if idade > mais_velho:
        n = nome
        mais_velho = idade
    if idade >= 18:
        cont_idade += 1
    genero = ' '
    while genero not in 'MF':
        genero = str(input('qual o genero:[M/F] ')).upper().strip()[0]
    if genero == 'M':
        cont +=1
print('os nomes digitados foram: ')
for c in lista:
    print(c)
print(f'''a pessoa mais velha é {n} que tem {mais_velho} anos.
existem {cont_idade} pessoas maiores de 18 anos
tem um total de {cont} homens''')


