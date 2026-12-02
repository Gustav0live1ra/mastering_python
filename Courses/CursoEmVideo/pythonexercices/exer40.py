#categorias por tempo de natação: iniciante, amador, profissional, mestre
print('Aqui você verá qual seu nível de acordo com sua experiência em natação!')
nvl = int(input('quantos anos você tem de experiência em natação? '))
if nvl == 1:
    print('\033[32mIniciante')
elif nvl > 1 and nvl <=4:
    print('\033[36mAmador')
elif 5 <= nvl <=10:
    print('\033[35mProfissional')
else:
    print('\033[31mMestre')