# Receber 5 notas e calcular a média.

controle = 1
soma = 0

while controle <= 10:
    nota = float(input('Informe a ' + str(controle) + 'ª nota: '))
    soma = soma + nota
    controle = controle + 1 # controle += 1
media = soma / (controle -1)
print(f'A média das notas informadas foi {media:.2f}')
print(controle)