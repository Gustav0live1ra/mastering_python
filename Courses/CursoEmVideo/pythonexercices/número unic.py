valores_unicos = []
while True:
    num = int(input('digite um número(número negativo pra parar): '))
    if num < 0:
        break
    if num not in valores_unicos:
        valores_unicos.append(num)
print('=-'*30)
valores_unicos.sort()
print(f'os valores digitados, em ordem crescente, foram:\n{valores_unicos}')
