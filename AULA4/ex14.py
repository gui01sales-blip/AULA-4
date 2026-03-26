soma = 0 
cont = 0

while True:
    n = int(input('Dgite n'))
    if n == 0:
        break
    soma += n
    soma += 1

if cont > 0:
    print(f'Media {soma / cont}')
else: 
    print('sem media')
