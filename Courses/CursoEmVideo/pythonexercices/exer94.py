lista = []
dict = {}
while True:
    dict['nome'] = str(input('Nome: '))
    dict['genero'] = str(input('Gênero: [F/M] ')).upper().strip()[0]
    while dict['genero'] not in 'FM':
        print('ERROR! please try only with letter F or M.')
        dict['genero'] = str(input('Gênero: [F/M] ')).upper().strip()[0]
    dict['idade'] = int(input('Idade: '))
    lista.append(dict.copy())
    dict.clear()
    resp = str(input('quer continuar? [S/N] ')).upper().strip()[0]
    while resp not in 'SN':
        print('ERROR! just answer with S or N.')
        resp = str(input('quer continuar? [S/N] ')).upper().strip()[0]
    # while True:
    #     if resp in 'SN':
    #         break
    #     print('ERROR! just answer with S or N.')
    #     resp = str(input('quer continuar? [S/N] ')).upper().strip()[0]
    if resp == 'N':
        break
print('-='*30)
print(f'A) Ao todo temos {len(lista)} pessoas cadastradas.')
idades = []
for d in lista:
    idades.append(d["idade"])
print(f'B) A média de idade é de {sum(idades) / len(idades):.1f} anos.')
print('C) As mulheres cadastradas foram:', end='')
for d in lista:
    if d["genero"] == 'F':
        print(f' "{d["nome"]}"', end='')
print()
print(f'D) lista de pessoas que estão acima da média: ')
for d in lista:
    if d["idade"] > sum(idades) / len(idades):
        print(f'nome = {d["nome"]}; gênero = {d["genero"]}; idade = {d["idade"]}.')
        #for k, v in d.items():
        #    print(f'    {k} = {v}; ', end='')
        #print()
