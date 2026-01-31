num = 0

while num <= 10:
    print(f'{num} ainda é menor que 10, vamos adicionar 1')
    num = num + 1

while True:
    digite = input('deseja continuar? se "sim", digite "Continuar", se "não", digite "parar": ')
    if digite == 'parar':
        print('fim do programa')
        break
    elif digite == 'continuar':
        print('Continuar')

        mes = int(input('digite o numero do mes: '))
if mes == 1:
    print('o seu mes indicado é janeiro')

elif mes == 2:
    print('o seu mes indicado é fevereiro')

elif mes == 3:
    print('o seu mes indicado é março')

elif mes == 4:
    print('o seu mes indicado é abril')

elif mes == 5:
    print('o seu mes indicado é maio')

elif mes == 6:
    print('o seu mes indicado é junho')

elif mes == 7:
    print('o seu mes indicado é julho')

elif mes == 8:
    print('agosto')

elif mes == 9:
    print('o seu mes indicado é setembro')

elif mes == 10:
    print('o seu mes indicado é outubro')

elif mes == 11:
    print('o seu mes indicado é novembro')

elif mes == 12:
    print('o seu mes indicado é dezembro')
    
nota1 = float(input('digite sua nota: '))
nota2 = float(input('digite sua segunda nota: '))

media = (nota1 + nota2) / 2

if media >= 7:
    print('Aprovado!')

elif 4 < media < 6:
    print('Recuperacao')

else:
    print('Reprovado')