somaIdade = 0

while True:
    idade = int(input('Informe sua idade: '))
    if idade == 99: break

    somaIdade = somaIdade + idade

print('A soma das idades foi: ', somaIdade)

for i in range(1,51,1):
    if i == 15: break
    print(i)