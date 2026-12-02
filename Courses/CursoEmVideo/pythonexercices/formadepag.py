print('='*10,'LOJAS PEDRAO DO ARROCHA','='*10)
valor_gasto = float(input('quanto você gastou em compras? R$ '))
print('FORMAS DE PAGAMENTO(escolha um dos números)')
print('[ 1 ] À vista em dinheiro\n[ 2 ] À vista em cartão\n[ 3 ] 2x no cartão\n[ 4 ] 3x ou mais no cartão')
forma_de_pagamento = int(input('qual é a opção?'))
if forma_de_pagamento == 1 :
    print('o valor total de {:.2f}R$ ficará {:.2f}R$ sendo pago à vista.'.format(valor_gasto, valor_gasto - (valor_gasto * 10/100)))
elif forma_de_pagamento == 2 :
    print('o total gasto sendo pago em cartão terá um desconto de 5%, indo de {}R$ para {}R$ '.format(valor_gasto, valor_gasto -(valor_gasto * 5/100)))
elif forma_de_pagamento == 3:
    print('você pagará o preço formal, dividindo-o em 2x de {:.2f}R$ sem juros'.format(valor_gasto / 2))
else:
    quantidade_de_parcelas = int(input('qual será a quantidade de parcelas?'))
    if quantidade_de_parcelas == 2:
        print('\033[31mPerdão, se você quiser dividir em 2x por favor aperte a opção [ 3 ]!!')
    else:
        print('você terá que pagar 20% de juros no valor total, que ficará {:.2f}R$'.format(valor_gasto+(valor_gasto*20/100)))
        print('O valor ficará {:.2f}R$ dividido em {} vezes.'.format((valor_gasto + (valor_gasto * 20/100)) / quantidade_de_parcelas , quantidade_de_parcelas))
