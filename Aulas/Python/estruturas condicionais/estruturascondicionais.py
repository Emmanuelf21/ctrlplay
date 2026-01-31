numero1 = 10
numero2 = 50
texto1 = 'Ctrl'
texto2 = 'Play'

#Igualdade
print(numero1 * 5 == numero2)
print(texto1 == texto2)

#Desigualdade
print(numero1 != numero2)
print(texto1 != texto2)

#Maior e Maior ou igual
print(numero1 > numero2)

#Ordem Alfabetica
print(texto1 >= texto2)

#Menor e Menor ou igual
print(numero1 < numero2)

#Ordem Alfabetica
print(texto1 <= texto2)

#primeiro deve-se tranformar o numero em string
print('12' < 'doze')

#Duas comparações em cadeia
print(1<2<3)

#O mesmo que 1<2<3
print(1 < 2 and 2 < 3)

#primeiro se compara 1 e 5 e depois 5 e 2
print(1 < 5 > 2)

#agora com o comando or
print(1==2 or 2 < 3)

#estrutura condicional simples
nota = 5

if nota >= 6:
    print('Aprovado')

elif 4 <= nota < 6:
    print('Recuperacao')

else:
    print('Reprovado')


