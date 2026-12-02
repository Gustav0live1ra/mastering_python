dict = {}
dict['nome'] = str(input('Nome do jogador: '))
partidas = int(input(f'quantas partidas {dict['nome']} jogou? '))
gols = []
for c in range(1, partidas + 1):
    gols.append(int(input(f'    quantos gols na partida {c}? ')))
dict['gols'] = gols[:]
dict['total'] = sum(gols)
print('-='*30)
print(dict)
print('-='*30)
for k, v in dict.items():
    print(f'o campo "{k}" tem o valor {v}')
print('-='*30)
print(f'o jogador {dict['nome']} jogou {partidas} partidas.')
for i, v in enumerate(dict['gols']):
    print(f'    => Na partida {i+1}, fez {v} gols.')
print(f'foi um total de {dict['total']} gols.')