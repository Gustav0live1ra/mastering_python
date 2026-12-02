dict = {}
dict['nome'] = str(input('Nome: '))
dict['ano de nascimento'] = str(input('Ano de nascimento: '))
dict['ctps'] = int(input('Carteria de trabalho (0 não tem): '))
from datetime import date
idade_atual = date.today().year - int(dict["ano de nascimento"])
if dict['ctps'] == 0:
    print('-='*30)
    print(f'nome: {dict["nome"]}')
    print(f'idade: {idade_atual}')
    print('Carteira de trabalho: não tem')
else:
    dict['ano de contratação'] = int(input('Ano de contratação: '))
    dict['salario'] = float(input('Salário: R$'))
    print('-='*30)
    print(f'''nome: {dict["nome"]}
idade: {idade_atual}
Ano de contratação: {dict["ano de contratação"]}
salário: R${dict["salario"]}
previsão de aposentadoria: {idade_atual + (35 - (date.today().year - dict["ano de contratação"]))} anos''')
    #idade + (35 - tempo de contribuição)

#for k, v in dict.items():
    #print(f'{k} = {v}')   
