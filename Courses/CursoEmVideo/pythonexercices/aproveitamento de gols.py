#crie um programa que leia o aproveitamento de um jogador de futebol.
#O programa vai ler o nome do jogador, quantas partidas ele jogou e o total de gols feitos.
#no fim, mostre seu aproveitamento, incluindo o nome, total de partidas, total de gols e a média de gols por jogo.
dict = {}
list = []
while True:
    dict['nome'] = str(input('Nome do jogador: '))
    dict['jogos'] = int(input(f"total de partidas que {dict['nome']} jogou: "))
    dict['gols'] = int(input(f"total de gols que {dict['nome']} fez: "))
    dict['aproveitamento'] = dict['gols'] / dict['jogos']
    list.append(dict.copy())
    dict.clear()
    resp = str(input('quer continuar? [S/N] ')).strip().upper()[0]
    if resp == 'N':
        break
print('-='*30)
print(f'{"Dados dos jogadores":^60}')
print('-='*30)
print()
for d in list:
    print(f'-- O aproveitamento de {d["nome"]} foi de {d["aproveitamento"]:.2f} gols por partida.') 
ranking = sorted(list, key=lambda x: x['aproveitamento'], reverse=True)
print()
print('-='*30)
print(f'{"== RANKING DOS JOGADORES ==":^60}')
for i, v in enumerate(ranking):
    print(f'{i+1}º lugar: {v["nome"]} com {v["aproveitamento"]:.2f} gols por jogo.')
