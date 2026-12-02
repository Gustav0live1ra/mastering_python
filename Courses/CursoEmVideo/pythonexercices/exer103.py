def ficha(j='<desconhecido>', n=0):
    print(f'O jogador {j} fez {n} gol(s) no campeonato.')


jogador = str(input('nome do jogador: ')) 
gols = str(input('gols feitos: '))
if gols.isnumeric():
    gols =int(gols)
else: 
    gols = 0
if jogador.strip() == '':
    ficha(n=gols)
else:
    ficha(jogador,gols) 
