cadastro = []
infos = []
for p in range(1,6):
    infos.append(str(input('qual o nome da pessoa? ')))
    infos.append(int(input('qual a idade da pessoa? ')))
    cadastro.append(infos[:])
    infos.clear()
for l in cadastro:
    print(f'{l[0]} tem {l[1]} anos de idade')

