def l():
    print('-='*20)


def contador(start, end, pace):
    if pace < 0:
         pace *= -1
    if pace == 0:
         pace = 1
    if end > start:
        l()
        print(f'contagem de {start} até {end} de {pace} em {pace}')
        if end <= 0:
            for n in range(start, end -1, pace):
                print(f'{n}', end=' ')
        else:
            for n in range(start, end +1, pace):
                    print(f'{n}', end=' ')
        print('FIM!')
        l()
    elif end < start:
        l()
        print(f'contagem de {start} até {end} de {pace} em {pace}')
        if end <= 0:
            for n in range(start, end -1, -pace):
                print(f'{n}', end=' ')
        else:
            for n in range(start, end +1, -pace):
                    print(f'{n}', end=' ')
        print('FIM!')
        l()
    else:
         print('sem sequencia ;-;')


contador(1,10,1)
contador(13,-3,-3)
print('agora sua vez de fazer alguma sequencia.')
contador(start = int(input('inicio: ')),
    end = int(input('fim: ')),
    pace = int(input('passo: ')))
