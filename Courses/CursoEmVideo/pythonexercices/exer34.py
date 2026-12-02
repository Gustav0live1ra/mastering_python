a = float(input('digite um número:'))
b = float(input('digite outro número:'))
c = float(input('digite mais um:'))
if a > b and a > c:
    maior = a
if b > a and b > c:
    maior = b
if c > a and c > b:
    maior = c
if a < b and a < c:
    menor = a
if b < a and b < c:
    menor = b
if c < a and c < b:
    menor = c
print('o maior e o menor número, respectivamente, são: {} e {}'.format(maior, menor))


