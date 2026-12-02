s = 0
print('abaixo estão todos os números multiplos de 3 que são impares:')
for c in range(3, 501, 2):
    if c % 3 == 0:
        print(c)
        s += c
print('abaixo está a soma entre todos eles:')
print(s)
