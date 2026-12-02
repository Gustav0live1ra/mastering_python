lista = []
for c in range(0,5):
    valor = int(input('digite um valor: '))
    if c == 0 or valor > lista[-1]:
        lista.append(valor)
        print('valor adicionado ao final da lista...')
    else:
        if valor < lista[0]:
            lista.insert(0, valor)
            print('valor adicionado na posição 0 da lista...')
        elif lista[0] < valor < lista[1]:
            lista.insert(1, valor)
            print('valor adicionado na posição 1 da lista...')
        elif lista[1] < valor < lista[2]:
            lista.insert(2, valor)
            print('valor adicionado na posição 2 da lista...')
        elif lista[2] < valor < lista[3]:
            lista.insert(3, valor)
            print('valor adicionado na posição 3 da lista...')
print(f'os valores digitados em ordem foram {lista}')


#lista = []
#for c in range(0,5):
    #n = int(input('digite um número: ))
    #if c == 0 or n > lista[-1]:
        #lista.append(n)
        #print('valor add no final da lista...')
    #else:
        #pos = 0
        #while pos < len(lista):
            #if n <= lista[pos]:
                #lista.insert(n)
                #print(f'valor add na posição {pos} da lista...')
                #break
             #pos+=1
#print(f'os valores digitados em ordem foram: {lista})
