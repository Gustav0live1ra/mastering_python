from time import sleep
times = ('flamengo','cruzeiro','bragantino','palmeiras','bahia','fluminense','atletico','botafogo','mirasssol','corinthians','gremio','ceara','vasco','são paulo','santos','vitoria','internacional','fortaleza','juventude','recife')
print(f'os times do brasileirão, em ordem alfabetica, são: {sorted(times)}')
sleep(1)
usu = '.'
while usu not in times:
    usu = str(input('de qual time você gostaria de ver a posição?(digite o nome do time): ')).lower().strip()
print(f'o {usu} está em {times.index(usu) + 1}° colocado')
