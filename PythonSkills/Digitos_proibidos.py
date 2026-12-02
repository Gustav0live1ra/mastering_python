def solve(n: int, d: int, digitos_proibidos: list[int]) -> int:
    while True:
      cont = 0
      for elemento in digitos_proibidos:
        if str(elemento) in str(n):
          cont = 1
      if cont == 1:
        n += 1
        continue
      else:
        break

    return n

print(solve(20,3,[2,3,4,5,6,7]))