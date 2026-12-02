cont = 0
mont = 0
for c in range(1,8):
    idade = int(input('em que ano a {}° pessoa nasceu?'.format(c)))
    if 2025 - idade < 18:
        cont += 1
    else:
        mont += 1
if cont >= 1 :
    print('Ao todo temos {} pessoa(s) menor(es) de idade.'.format(cont))
else:
    print('não há nenhuma pessoa menor de idade, todas são maiores de idade.')
if mont >= 1:
    print('Temos {} pessoa(s) maior(es) de idade.'.format(mont))
else:
    print('não há nenhuma pessoa maior de idade, todas são menores de idade.')
