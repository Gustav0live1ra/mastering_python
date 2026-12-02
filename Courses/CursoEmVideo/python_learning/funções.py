def soma(a,b):
    print(f'A= {a} e B= {b}')
    soma = a + b
    print(f'A soma de {a} + {b} é igual a {soma}')


soma(a=3,b=5)
soma(b=98213,a=6154)
soma(6,5)
print()

def contador(*num):
    print(num)


contador(5,3,4,2,1,7)
contador(8,6,7)
print()

def dobra(valor):
    for i,v in enumerate(valor):
        valor[i] = v*2
    #while pos < len(valor):
        #valor[pos] #= 2
    
valores = [7,10,20,4,5,2,3,4,1,8]
dobra(valores)
print(valores)

def soma_(*valores):
    s = 0
    for num in valores:
        s += num
    print(f'a soma dos elementos {valores} equivale a {s}')


soma_(2,31,12,3,5,6,7,8,9)


def fatorial(num=1,):
    f = 1
    for c in range(num, 0, -1):
        f *= c
    return f

def par(n=0):
    if n % 2 == 0:
        return True
    else:
        return False
    
