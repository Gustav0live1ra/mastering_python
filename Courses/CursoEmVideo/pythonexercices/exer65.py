#mostre quantos valores foram digitados, a média, o menor e o maior valor e no final
#pergunte se o usuario quer continuar ou n
n = s = q = maior =  0
menor = 999999
resposta = 's'
while resposta in 'Ss':
    n = float(input('digite um número: '))
    resposta = str(input('quer continuar[S/N]: ')).strip()[0]
    s += n
    if n > maior:
        maior = n
    if n < menor:
        menor = n
    q+=1
print(f'você digitou {q} números e a média entre eles é de {s/q:.2f}')
print(f'o maior valor digitado foi {maior} e o menor foi {menor}')

