from time import sleep
n = str(input('qual é o seu nome completo?')).strip().lower()
print('verificando se seu nome tem Silva...')
sleep(2.5)
print('silva' in n)
if n.count('silva') >= 2:
    print('você tem {} vezes o nome Silva no seu nome \033[31mXD'.format(n.count('silva')))
