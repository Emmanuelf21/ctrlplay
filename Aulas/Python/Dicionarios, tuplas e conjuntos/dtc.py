#TUPLAS
#tupla é uma lista imutavel, depois de criada não pode ser alterada
t = (1,2,3)

#Voce tambem pode variar os tipos de dados
t = ('um',2,'tres',True,4.5,'cinco',False)

print(t[2])
print(t[2:5])

t = (1,2,3,3,2,1,4,5,6,7,4,3,2)

#o metodo len() funciona tambem para tuplas
print(len(t))

#use .index com o valor de parametro para retornar o indice do mesmo
print(t.index(7))

#use .count() para saber quantas vezes determinado item apareceu na tupla
print(t.count(2))

#CONJUNTOS(SETS)
#sets são lista que não podem conter valores repetidos

x = set()

x.add(1)
x.add(2)
print(x)
x.add(1)
print(x)

a = True
b = False

#os valores booleanos podem ser atribuidos por meio de expressões

c = 1 < 2
d = 7 > 10
e = None

print(a,b,c,d,e)

#DICIONARIO
#o dicionario é um tipo de codigo para armazenar valores

#cria um dicionario com {} e : que significa uma chave e um valor

dicionario = {'chave1':'valor1','chave2':'valor2'}
print(dicionario['chave2'])

dicionarioinglesportugues = {'dog':'cachorro','cat':'gato'}
print(dicionarioinglesportugues['cat'])

dicionario2 = {'key1':123,'key2':[12,23,33],'key3':['item0','item1','item2']}
#podemos chamar itens de uma lista presente na posição referente a chave 'key3'
print(dicionario2['key3'][0])

#podemos chamar metodos nos itens tambem
print(dicionario2['key3'][0].upper())
dicionario2['key1'] = dicionario2['key1'] - 123

#cria um novo dicionario
d = {}

#cria uma chave por associação
d['parrot'] = 'Papagaio'

#pode fazer isso com qualquer objeto
d['resposta'] = 42

print(d)

d = {'parrot':'papagaio','resposta':42,'Ctrl':'Play'}

#Retorna uma lista de todas as chaves
print(d.keys())

#pega todos os valores
print(d.values())

#metodo para retornar as tuplas de todos os itens
print(d.items())