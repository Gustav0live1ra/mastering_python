l = []
lista = []
while True:
    l.append(str(input('Aluno: ')))
    l.append(float(input('primeira nota: ')))
    l.append(float(input('segunda nota: ')))
    l.append(float(input('terceira nota: ')))
    lista.append(l[:])
    l.clear()
    resp = str(input('quer continuar?[S/N] ')).upper().strip()[0]
    if resp == 'N':
        break
print('=-' * 30)
print(f'{"num.":<4}{"NOME":>8}{"MÉDIA":>12}')
print('---'*12)
for i, l in enumerate(lista):
    print(f'{i+1:<4}{l[0]:>8}{(l[1]+l[2]+l[3]) / 3:>12.1f}')
print('---'*12)
while True:
    nota_aluno = int(input('As notas de qual aluno você gostaria de ver(num. do aluno): [digite 999 para parar] '))
    if nota_aluno == 999:
        break
    print(f'as notas de {lista[nota_aluno-1][0]} são: {lista[nota_aluno-1][1:]}')
    