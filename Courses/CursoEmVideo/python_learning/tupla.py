lanche = 'frango', 'macarrão', 'almondega', 'feijão', 'pudim'

for c in lanche:
    print(f'comi {c}')
for cont in range(0, len(lanche)):
    print(f'comi em {cont + 1}° lugar {lanche[cont]}')
for pos, comida in enumerate(lanche):
    print(f'comi em {pos + 1}° lugar {comida}')

