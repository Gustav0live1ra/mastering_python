#radar eletronico
from random import randint
from time import sleep
print('\nAnalisando a velocidade atual do veiculo...\n')
sleep(2.5)
v = randint(10,200)
if v <= 80 :
    print('sua velocidade atual é de {} km, tudo certo, vai com Deus!'.format(v))
else:
    print('LIMITE DE VELOCIDADE EXCEDIDO! você terá que pagar uma multa de {:.2f}R$ por ter passado no radar a {} km/h.'.format((v - 80)*7, v))
