tupla = ('APRENDER', 'PROGRAMAR', 'LINGUAGEM', 'PYHTON',
           'CURSO', 'GRATIS', 'TRABALHAR', 'ESTUDAR', 'PRATICAR',
           'MERCADO', 'PROGRAMADOR', 'FUTURO')
for palavra in tupla:
    print(f'\nna palavra {palavra}, contém as vogais: ', end='')
    for letra in palavra:
        if letra in 'AEIOU':
            print(letra, end=' ')
