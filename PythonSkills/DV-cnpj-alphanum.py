def dv_cnpj_alfanumerico(cnpj: str) -> str:
    lista = [5,4,3,2,9,8,7,6,5,4,3,2] #lista dos pesos
  #dv1
    if len(cnpj) == 12:
      DV_1 = 0
      for p, i in enumerate(cnpj):
        i = ord(i) - 48 #valor ascii de i - 48
        DV_1 += i * lista[p] 

      if DV_1 % 11 < 2: #definição de dv1
        DV_1 = 0
      else:
        DV_1 = 11 - (DV_1 % 11)
  #dv2
      cnpj += str(DV_1) #add dv1 no fim de cnpj
      lista.insert(0,6) #add 6 no inicio da lista
      
      DV_2 = 0
      for p, i in enumerate(cnpj):
        i = ord(i) - 48
        DV_2 += i * lista[p]

      if DV_2 % 11 < 2: #definição de dv2
        DV_2 = 0
      else:
        DV_2 = 11 - (DV_2 % 11)

      return (f'1° DV: {DV_1}, 2° DV: {DV_2}')
    
    else:
        print("CNPJ inválido")
        novo_cnpj = (str(input("digite os 12 primeiros caracteres: ")))
        return dv_cnpj_alfanumerico(novo_cnpj) #recursão
    
print(dv_cnpj_alfanumerico(str(input("digite os 12 primeiros caracteres: "))))