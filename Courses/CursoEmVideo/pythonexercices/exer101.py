def voto(ano):
    from datetime import date
    idade_atual = date.today().year - ano
    print(f'com {idade_atual} anos: ', end='')
    if idade_atual < 16:
        return 'NÃO VOTA'
    elif 15 < idade_atual < 18 or idade_atual > 75:
        return 'VOTO OPCIONAL'
    else:
        return 'VOTO OBRIGATÓRIO'
print('-'*20)
ano = int(input('Ano de nascimento: '))
print(voto(ano))
