def faixa_etaria(idade):
    if idade <= 0:
        return ' idade invalida'
    if idade < 12 :
        return 'criança'
    elif idade < 12:
        return 'Adolescente'
    else:
        return 'Adulto'
    
while True :
    idade = input('Digite a Idade ou SAIR: ')
    if idade.lower() == 'sair':
        break
    print(faixa_etaria(int(idade)))

print('Ate msis...')