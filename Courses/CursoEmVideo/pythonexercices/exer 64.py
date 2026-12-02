#quantidade e soma dos números digitados em while
soma = cont = 0
while True:
    v = int(input('digite um número [digite 999 para parar]: '))
    if v == 999:
        break
    soma += v
    cont += 1
print(f'você digitou {cont} números e a soma entre eles é {soma}')

