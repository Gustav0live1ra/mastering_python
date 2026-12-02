from time import sleep
print('Seja bem-vindo ao programa verificador de tempo para o alistamento militar')
at = int(input('digite seu ano de nascimento: '))
idade = 2025 - at
print('de acordo com a sua idade...')
sleep(2)
if idade > 18 and idade > 18 + 1:
    print('Ja passou do tempo de você se alistar. Você está atrasado {} anos.'.format(idade - 18))
elif idade < 18 and idade < 18 - 1 :
    print('ainda falta tempo para você se alistar, cerca de {} anos.'.format(18 - idade))
elif idade - 18 == 1:
    print('Já passou do tempo de se alistar. Você está atrasado 1 ano.')
elif 18 - idade == 1:
    print('ainda falta 1 ano para você se alistar.')
else:
    print('você está no tempo exato de se alistar.')
