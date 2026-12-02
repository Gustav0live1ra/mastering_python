n = int(input('digite um número inteiro: '))
print('''Escolha uma das bases para conversão:
[ 1 ] converter para Binario
[ 2 ] converter para Octal
[ 3 ] converter para hexadecimal''')
escolha = int(input('sua escolha: '))
if escolha == 1:
    print('{} convertido para Binario será igual a {}'.format(n, bin(n)[2:]))
elif escolha == 2:
    print('{} convertido para Octal será igual a {}'.format(n, oct(n)[2:]))
elif escolha == 3:
    print('{} convertido para hexadecimal será igual a {}'.format(n, hex(n)[2:]))
else:
    print('Resposta inválida. Escolha uma das três opções(1, 2 ou 3)!')

