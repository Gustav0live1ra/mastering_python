from time import sleep
print('Bem vindo ao programa calculador de média!')
m1 = float(input('digite sua primeira nota:'))
m2 = float(input('digite sua segunda nota:'))
me = (m1 + m2)/2
print('calculando média...')
sleep(2)
if me >= 7:
    print('parabéns, você foi aprovado com {:.1f} pontos.'.format(me))
elif me >= 5 and me < 7:
    print('você ficou de recuperação, com {:.1f} pontos'.format(me))
else:
    print('você reprovou, ficou com {:.1f} pontos de média. Sinto muito.'.format(me))
