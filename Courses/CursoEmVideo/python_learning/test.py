from time import sleep
n1 = float(input('digite a primeira média do aluno:'))
n2 = float(input('a segunda:'))
n3 = float(input('a terceira:'))
m = n1 + n2+ n3
print('carregando resultado...')
sleep(2)
if m >= 21:
    print('o aluno ficou na média, com {:.1f} pontos'.format(m))
if m <= 10:
    print('o aluno nem com recuperação fica na média, precisando tirar um total de {:.1f} pontos'.format(21-m))
else:
    print('o aluno ficou abaixo da média.\nPara recuperar sua nota ele precisará tirar no minimo {:.1f} na recuperação!'.format(21-m))
