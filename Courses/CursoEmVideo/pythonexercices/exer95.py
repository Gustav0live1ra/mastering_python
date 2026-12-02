dict = {}
lista_jogadores = []
while True:
    dict['nome'] = str(input('Nome do jogador: '))
    partidas = int(input(f'quantas partidas {dict['nome']} jogou? '))
    gols = []
    for c in range(1, partidas + 1):
        gols.append(int(input(f'    quantos gols na partida {c}? ')))
    dict['gols'] = gols[:]
    dict['total'] = sum(gols)
    lista_jogadores.append(dict.copy())
    dict.clear()
    resp = str(input('quer continuar? [S/N] ')).upper()[0]
    if resp == 'N':
        break 
print('-='*40)
print('cod. 'f'{"nome":^30}{"gols":^15}{"total":^30}')
print('--'*40)
for i, v in enumerate(lista_jogadores):
    print(f'  {i+1}  {v["nome"]:^30}{str(v["gols"]):^15}{v["total"]:^30}')
print('--'*40)
while True:
    busca = int(input('mostrar dados de qual jogador? (999 para parar): '))
    if busca == 999:
        break
    elif busca > len(lista_jogadores) or busca < 0:
        print(f'ERRO! não existe jogador com o código {busca}! try again.')
    else:
        print(f' -- LEVANTAMENTO DO JOGADOR {lista_jogadores[busca-1]["nome"]}:')
        for p, g in enumerate (lista_jogadores[busca-1]["gols"]):
            print(f'    no jogo {p+1} fez {g} gols.')
        print('--'*40)
print('<< VOLTE SEMPRE >>')