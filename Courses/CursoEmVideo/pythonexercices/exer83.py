list1 = []
list2 = []
expr = str(input('digite uma expressão: '))
for letra in expr:
    if letra == '(':
        list1.append(letra)
    elif letra == ')':
        list2.append(letra)
if expr[0] == '(' and expr[-1] == ')':
    if len(list1) == len(list2):
        print('Sua expressão está correta!')
    else:
        print("sua expressão está errada!")
else:
    print('sua expressão está matemáticamente errada!')
