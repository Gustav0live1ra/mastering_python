a = int(input('qual ano você quer analisar?'))
if a % 4 == 0 and a % 100 == 0 or a % 400 ==0:
    print('o ano {} é bissexto'.format(a))
else:
    print('o ano {} não é bissexto'.format(a))