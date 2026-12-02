n = int(input('digite um número:'))
unidade = n // 1 % 10
dezena = n // 10 % 10
centena = n // 100 % 10
milhar = n // 1000
print('analisando o número...\nunidade: {}\ndezena: {}\ncentena: {}\nmilhar: {}'.format(unidade, dezena, centena, milhar))




