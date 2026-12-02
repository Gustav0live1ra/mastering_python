f = str(input('digite uma frase:')).strip().lower()
print('a letra A aparece {} vezes nessa frase'.format(f.count('a')))
print('a primeira letra A apareceu na posição {}'.format(f.find('a')))
print('a última letra A apareceu na posição {}'.format(f.rfind('a')))
