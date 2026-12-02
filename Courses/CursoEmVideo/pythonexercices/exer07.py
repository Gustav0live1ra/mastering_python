m = float(input('uma distância em metros:'))
print('')
print('essa distância correspode a:\n\n{:.0f}cm\n\n{:.0f}mm\n\n{}km'.format(m*100, m*1000, m/1000))
