genero = str(input('qual o gênero da pessoa?[M/F]\n')).upper()[0].strip()
while genero not in 'MmFf':
    genero = str(input('gênero inválido, digite corretamente para dar prosseguimento ao programa:')).upper()[0].strip()
print('gênero {} registrado com sucesso!'.format(genero))