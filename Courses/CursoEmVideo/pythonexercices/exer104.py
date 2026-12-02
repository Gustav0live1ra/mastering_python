def leiaint(msg):
    num = input(msg)
    if num.isnumeric() == False: 
        while num.isnumeric() == False:
            print('\033[31mErro! Por favor digite um número inteiro.\033[m')
            num = input(msg)
        
    return num
    

num = leiaint('digite um número: ')
print(f'o número digitado foi {num}.')

