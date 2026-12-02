#aumento ou redução de salario
s = float(input('qual é o salário do funcionario?'))
if s <= 5000 :
    aumento = (15/100 * s)
    print('o salário deste funcionario terá um aumento de 15%({:.2f}), totalizando {:.2f}'.format(aumento, s + aumento))
else:
    reducao = (10/100 * s)
    print('com esse salário, o funcionario sofrerá uma redução de 10%({:.2f}), totalizando {:.2f}'.format(reducao ,s - reducao))
