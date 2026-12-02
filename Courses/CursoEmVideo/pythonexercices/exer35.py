casa = float(input('Qual o valor da casa? R$'))
salario = float(input('Qual o salário do comprador? R$'))
tempo = int(input('Quantos anos de financiamento?'))
pm = casa / (tempo * 12)
print('Para pagar essa casa de {:.2f} R$ em {} anos, o comprador terá que pagar {:.2f} R$ mensalmente'.format(casa, tempo, pm))
if pm <= salario * 30/100:
    print('\033[32mo Empréstimo é possivel!!')
else:
    print('\033[31mEmpréstimo negado.')
