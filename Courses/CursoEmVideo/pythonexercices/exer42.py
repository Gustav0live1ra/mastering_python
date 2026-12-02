peso = float(input('qual seu peso? (Kg)'))
alt = float(input('qual sua altura (m)'))
imc = peso / alt ** 2
if imc < 18.5:
    print('seu imc é {:.2f}'.format(imc))
    print('você está abaixo do peso')
elif 18.5 <= imc < 25:
    print('seu imc é {:.2f}'.format(imc))
    print('você está no peso ideal, muito bem!')
elif 25 <= imc < 30:
    print('seu imc é {:.2f}'.format(imc))
    print('você está acima do peso')
elif 30 <= imc < 40 :
    print('seu imc é {:.2f}'.format(imc))
    print('você está obeso, perder peso que é bom ngm quer né')
else:
    print('seu imc é {:.2f}'.format(imc))
    print('você está no estágio de obesidade mórbida... procure um nutricionista URGENTE.')
