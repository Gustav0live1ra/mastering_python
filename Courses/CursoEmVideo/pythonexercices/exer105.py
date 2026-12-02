def notas(*nota, sit = False):
    dict = {}
    dict['notas'] = nota

    #total de alunos
    dict['alunos'] = len(nota)

    #maior nota
    maior = 0
    for n in nota:
        if n > maior:
            maior = n
    dict['maior'] = maior #dict['maior'] = max(nota)

    #menor nota    
    menor = 0
    for n in nota:
        if n == nota[0]:
            menor = n
        if n < menor:
            menor = n
    dict['menor'] = menor #dict['menor'] = min(nota)

    #média
    dict['média'] = sum(nota) / len(nota)

    #situação(opc)
    if sit == True:
        if dict['média'] < 5:
            dict['situação'] = 'RUIM'
        elif 5 < dict['média'] <=7:
            dict['situação'] = 'Na média'
        else:
            dict['situação'] = 'BOA'
    
    return dict


resp = notas(2.5,5.5,4.4,9,7.2, sit=True)
print(resp)
