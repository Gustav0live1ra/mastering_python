#pessoas = {'nome': 'enzo', 'genero': 'm', 'idade': '12'}
#del pessoas['genero']
#pessoas['nome'] = 'lucas'
#pessoas['peso'] = '60kg'
#print(f'o {pessoas["nome"]} tem {pessoas["idade"]} anos')
#for k, v in pessoas.items():
#    print(f'{k} = {v}')

est = {}
brasil = []
for c in range(0,3):
    est['uf'] = str(input('UF: '))
    est['Estado'] = str(input('Estado: '))
    brasil.append(est.copy())
for e in brasil:#laço para acessar cada dicionario dentro da lista
    for v in e.values():#laço para acessar cada elemento dentro do dicionario
        print(v)


