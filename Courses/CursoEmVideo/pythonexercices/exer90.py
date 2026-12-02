dict = {}
dict['nome'] = str(input('nome do aluno: '))
dict['média'] = float(input(f'média de {dict['nome']}: '))
if dict['média'] >= 7:
    dict['situação'] = 'Aprovado'
else:
    dict['situação'] = 'reprovado'
print('-='*30)
print(f'''O nome do aluno é {dict["nome"]}
A média desse aluno é {dict["média"]}
A situação desse aluno é {dict["situação"]}''')
#for k, v in dict.items():
    #print(f'{k} = {v}')

