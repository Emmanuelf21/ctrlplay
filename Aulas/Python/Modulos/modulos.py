#Bem-vindo a aula de hoje :)

#import = para importar bibliotecas

#sqrt = para fazer calculos de raiz quadrada

#floor = para arredondar um numero para baixo

#ceil = para arredondar um numero para cima

#:.2f = para o resultado aparecer apenas com duas casas decimais

#from biblioteca importe função = para importar uma função especifica
import math
num = int(input('Digite um numero: '))
raiz = math.sqrt(num)
print('A raiz de {} é igual a {:.2f}'.format(num, raiz))

from calculadora import soma, subtracao, multiplicacao

num1 = int(input('Digite o primeiro valor: '))
num2 = int(input('Digite o segundo valor: '))

mais = soma(num1, num2)
produto = multiplicacao(num1, num2)

print(f'A soma de {num1} e {num2} é {mais}.')
print(f'A multiplicação de {num1} e {num2} é {produto}.')



import os
os.remove("arquivo.txt")
if os.path.exists("calculadora.py"):
    os.remove("calculadora.py")
else:
    print("O arquivo não existe")
import calculadora

print(dir(math))







