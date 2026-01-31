#Criando Strings

#Uma Palavra
string1 = "oi!"

#Uma Frase
string2 = "oi, tudo bem?"

#com aspas simples
string3 = 'Ctrl+Play - escola de programação e robótica'

print(string1)
print(string2)
print(string3)

#tres formas para imprimir uma string, utilizar a função print() é a mais adequada!
string4 = 'teste'
print(string4)
print('teste')


#Saltando linhas e acrescentando espaços
#utilize \n para saltar linhas
print('Saltando \n\n linhas \n !')

#utilize \t para acrescentar espaços maiores em textos
print('olá \t ctrl+play')

#função len()
#veja quantos caracteres formam a frase a seguir
frase = 'ctrl+play - escola de programação e robotica'
print(len(frase))

#indexação em strings
nome = 'Gabriel de Magalhaes'
#imprimindo a primeira letra do nome
print(nome[0])

nome = 'Gabriel de Magalhaes'

#imprimindo a partir de um caracter
print(nome[7:])

#imprimindo a partir de um caracter
print(nome[:7])

#imprimindo uma parte de uma string
print(nome[10:15])

#tambem pode ser usado numeros negativos para retroceder
print(nome[-1])

#tudo menos a ultima letra
print(nome[:-1])

#imprime uma frase saltando letras de 2 em 2
frase = 'escola de robotica e programacao'
print(frase[::2])

#Find
#utilize a função find() para encontrar caracteres dentro de uma string
email = 'gabriel@magalhaes.com.br'
print(email.find('@'))

#Count
#utilize a função count() para contar caracteres dentro de uma string
email = 'gabriel@magalhaes.com.br'
print(email.count('.'))

#parei aqui

#Imutabilidade
teste = 'imutabilidade'
teste[0] = 'm'

#concatenação
nome = 'Gabriel'
sobrenome = 'magalhaes'
print(nome+sobrenome)

#repetição
print(sobrenome * 7)

#Str()
#Numeros não podem ser concatenados com strings
numerodeirmaos = 2

#use a função str() para transformar numeros em strings
print('Voce tem ' + str(numerodeirmaos) + ' irmaos')

#Metodos de String
exemplo = 'Ctrl+Play - escola de programacao e robotica'

#coloca tudo em maiusculo
print(exemplo.upper())

#coloca tudo em minusculo
print(exemplo.lower())

#divide o string em espaços em branco
cadapalavra = exemplo.split()
print(cadapalavra[2])

#divide em um elemento especifico (não inclui o elemento que foi dividido)
cadapalavra = exemplo.split('-')
print(cadapalavra[1])

#Entrada de Dados
nome = input('Digite seu nome: ')
print('\n Ola '+nome)






