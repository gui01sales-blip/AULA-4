nota = float(input('Nota: '))
freq = float(input('Freq: '))

if nota >= 7 and freq >= 75: 
    print('REPROVADO POR FALTA')
    
elif nota >= 7:
    print("APROVADO")
elif nota >= 5:
    print('AF')
else:
    print('DP')