d = int(input('Por quantos dias o carro foi alugado?'))
km = float(input('quantos km rodados?'))
print('o preço a pagar é de {:.2f}R$'.format(d*60 + km*0.15))