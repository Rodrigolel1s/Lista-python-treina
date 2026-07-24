numero = int(input('Digite um número inteiro: '))

soma = 0
parcela = 1
texto = ''
while parcela <= numero:
    if parcela == numero:
        texto = texto + str(parcela) + ' -> '
    else:
        texto = texto + str(parcela) + ' + '
    soma = soma + parcela
    parcela = parcela + 1

print(f'A soma ao decompor foi {texto} {soma}')