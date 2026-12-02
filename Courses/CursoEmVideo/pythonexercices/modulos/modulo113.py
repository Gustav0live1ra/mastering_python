def leiaint(n):
    num = input(n)
    while True:
        if num.isnumeric():
            num = int(num)
            break
        else:
            print('\033[31mERRO: Digite um número inteiro válido.\033[m')
            num = input(n)
    return num

def leiafloat(n):
    num = input(n)
    while True:
        if ',' in num:
            num = num.replace(',','.')
        try:
            float(num)
            return num
        except:
            print('\033[31mERRO: digite um número real válido\033[m')
            num = input(n)