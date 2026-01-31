convidados = ['Lucas','Fernanda','Carlos','Mariana','Joao']
print(convidados)


#os indices de python começam com o valor 0
print('Primeiro convidado da festa: ' + convidados[0])

#acessando o penultimo convidado
print(convidados[-2])

#substituindo um convidado
convidados[0] = 'Gabriel'
print(convidados)

#adicionando novos convidados
convidados.append('Laura')
print(convidados)

#adicionando um novo convidado em uma ordem exata
convidados.insert(0,'Maria')
print(convidados)

#removendo convidados
del convidados[4]
print(convidados)

#removendo convidados do ultimo até o primeiro consecutivamente
convidadoremovido = convidados.pop()
print(convidadoremovido)
print(convidados)

#remover convidado especifico com pop
segundo = convidados.pop(1)
print('Removeu' + segundo)
print(convidados)

#remover um convidado especifico sem saber a posição dele
viajando = 'Ana'
convidados.remove(viajando)
print(viajando + ' não vai a festa, pois esta viajando')
print(convidados)

#para organizar em ordem alfabetica nossos convidados
convidados.sort()
print(convidados)

#para organizar em ordem alfabetica nossos convidados mas em ordem inversa
convidados.sort(reverse=True)
print(convidados)

#para organizar com o comando sorted()
#print(sorted(convidados))

#para organizar ao inverso com o comando sorted()
print(sorted(convidados, reverse=True))

#para reverter a ordem da lista
convidados.reverse()
print(convidados)

#para ler quantos convidados tem na lista
print(len(convidados))

#para criar uma lista de numeros
numeros = list(range(1,11))
print(numeros)

#para ver o menor numero da lista
print(min(numeros))

#para ver o maior numero da lista
print(max(numeros))

convidados2 = convidados[:]
print(convidados2)

#Fazendo uma planilha com matrizes
timesxpessoas = [['Palmeiras','Flamengo','Sport','Treze','Cruzeiro'],['Jose','Maria','Thiago','Pablo','Luana']]
print(timesxpessoas[1][2])
print(timesxpessoas[0][2])