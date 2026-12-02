try:
    n = int(input('numerador: '))
    d = int(input('denominador: '))
    a = n/d
except ZeroDivisionError:
    print('sinto muito. Não existe divisão por zero.')
except (ValueError, TypeError):
    print('Erro. Digite dois valores inteiros.')
except KeyboardInterrupt:
    print('O usuário preferiu não informar os dados.')
except Exception as erro:
    print(f'o erro encontrado foi {erro.__cause__}')
else:
    print(f'a divisão é {a}')
finally:
    print('volte sempre!')