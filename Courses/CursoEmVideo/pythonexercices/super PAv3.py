first_number= int(input('first number: '))
reason = int(input('reason of the PA: '))
total = 0
a = first_number
cont_of_terms = 1
repeat = 10
while repeat != 0:
    total += repeat
    while cont_of_terms <= total:
        print('{} -> '.format(a), end='')
        a += reason
        cont_of_terms += 1
    print('STOP')
    repeat = int(input('how many more numbers do you want add: '))
print('PA finished with {} totals terms'.format(total))








