
def convertebinario(n, list):
    contador = resto = 0
    while n > 0: 
        resto = n % 2    

        list.append(resto)
        n = n // 2
        contador +=1


def convertedecimal(listasoma):
    decimal = 0
    for c in range(0, len(listasoma)):
    
        decimal = decimal + (listasoma[c] * (2**c))

    return decimal


lista = []
lista2 = []
n = int(input("digite um valor: "))
n2 = int(input("digite outro valor: "))

convertebinario(n,lista)

convertebinario(n2,lista2)

lista.reverse()
# for c in range(0, len(lista)):
#     print(lista[c], end='')

    
print()

lista2.reverse()
# for c in range(0, len(lista2)):
#     print(f"{lista2[c]}", end='')


print()

# caso as listas tenham tamanho diferente, preenche as lacunas com 0 a esquerda na lista que tiver menor tamanho
listasoma = []
while True:
    if len(lista) == len(lista2):
        break
    
    if len(lista) > len(lista2):
        lista2.insert(0,0)
    else:
        lista.insert(0,0)

lista.reverse()
lista2.reverse()

soma = 0
subiu = 0
for c in range(0,len(lista)):
    soma = lista[c] + lista2[c] + subiu
    
# se soma é 2 ou 3 então sobe 1 para o proximo numero, se for 1 ou 0 então sobe 0 (nada).
    subiu = soma // 2

# se soma for 3 ou 1 então resta 1 e adiciona esse resto na lista, se for 2 ou 0 resta 0 e adiciona esse resto na lista.
    soma = soma % 2
    listasoma.append(soma)

if(subiu==1):
    listasoma.append(subiu)

#listasoma.reverse() 

decimal = convertedecimal(listasoma)

print(f"A soma é: {decimal}")


