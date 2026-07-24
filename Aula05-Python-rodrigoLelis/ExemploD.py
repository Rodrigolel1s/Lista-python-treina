numero = int(input('Digite um numero: '))

for parcela in range(1,11):
    resultado = numero * parcela
    print(f'{numero} X {parcela} = {resultado}')


    
parcelaWhile = 1
numero2 = int(input('Digite novamente um número inteiro: '))
while parcelaWhile <= 10:
    resultado2 = numero2 * parcelaWhile
    print(f'{numero2} X {parcelaWhile} = {resultado2}')
    parcelaWhile = parcelaWhile + 1