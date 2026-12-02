from urllib import request

try:
    site = request.urlopen('https://www.youtube.com.br')
except:
    print('o site youtube não está acessível no momento')
else:
    print('consegui acessar o youtube :)')