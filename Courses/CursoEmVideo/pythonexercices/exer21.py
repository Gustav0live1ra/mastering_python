nome = str(input('digite seu nome completo:')).strip()
print('é uma honra te conhecer, {} / {}.'.format(nome.upper(),nome.lower()))
print('seu nome tem um total de {} letras'.format(len(''.join(nome.split()))))
pn = nome.split()
print('seu primeiro nome é {} e {} letras o compõem'.format(pn[0], len(pn[0])))


