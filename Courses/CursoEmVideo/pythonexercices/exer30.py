from time import sleep
km = float(input('Quantos km será a viagem?'))
print('processando preço da viagem...')
sleep(3)
p = km * 0.5
if km <=200:
    print('Com essa distância, sua viagem custurá {:.2f} R$'.format(p))
else:
    print('Para distâncias acima de 200 km o valor da viagem é reduzido.\nAo invés de pagar {:.2f} você vai pagar {:.2f} R$'.format(km*0.5, km * 0.45))
