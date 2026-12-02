a = 0
mais_velho = 0
n = ''
mulheres_com_menos_de_20 = 0
for c in range(1,5):
    nome = str(input('Nome da {}° pessoa: '.format(c)))
    idade = int(input('Idade dele(a): '))
    genero = str(input('Gênero: ')).strip().lower()
    a += idade
    if c == 1 and genero == 'masculino':
        mais_velho = idade
        n = nome
    elif idade > mais_velho and genero == 'masculino':
        mais_velho = idade
        n = nome
    if genero == 'feminino' and idade < 20:
        mulheres_com_menos_de_20 += 1
if mais_velho == 0:
    print('não há nenhum homem nesse grupo')
else:
    print('o homem mais velho tem {} anos e se chama {}'.format(mais_velho ,n))
if mulheres_com_menos_de_20 == 0:
    print('não há nenhuma mulher com menos de 20 anos nesse grupo')
elif mulheres_com_menos_de_20 == 1:
    print('há apenas 1 mulher com menos de 20 anos nesse grupo')
else:
    print('tem {} mulheres com menos de 20 anos nesse grupo'.format(mulheres_com_menos_de_20))
print('a média de idade desse grupo é {:.1f} anos'.format(a / 4))
