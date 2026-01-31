def boas_vindas():
    print('Bem-vindo À Ctrl+Play!')

boas_vindas()

def boas_vindas(nomedeusuario):
    print('Bem-vindo,', nomedeusuario,'a Ctrl+Play!') 

boas_vindas('gabriel')

#argumentos posicionais:
def velocidade(distancia,tempo):
    print(distancia/tempo)

velocidade(10,5)

#argumentos nomeados
def velocidade(tempo=5, distancia=100):
    print(distancia/tempo)

velocidade(7,10)

#valores predefinidos
def velocidade(tempo,distancia=1000):
    print(distancia/tempo)

velocidade(50)

#retornando valores
def menor(a, b):
     if a<=b:
         return a
     else:
       return b

a = 6
b = 3

print("o menor valor entre",a,'e',b,'é',menor(a,b))

#Passando um número arbitrário de argumentos(função de receita)
def prepara_acai(*ingredientes, tamanho='medio'):
    print('\n Preparando um acai', tamanho,'com os seguintes ingredientes: ')
    for ingrediente in ingredientes:
        print('-',ingrediente)

prepara_acai('banana','granola')
prepara_acai('morango','kiwi','leite em po',tamanho='grande')
prepara_acai('banana',tamanho='pequeno')
prepara_acai()

#função composta
def menor(lista):
    menorvalor = lista[0]
    for x in lista:
        if(x<menorvalor):
            menorvalor=x
    return menorvalor

def maior(lista):
    maiorvalor=lista[0]
    for x in lista:
        if(x>maiorvalor):
            maiorvalor=x
    return maiorvalor

def maioremenor(lista):
    print('maior:',maior(lista))
    print('menor:',menor(lista))

maioremenor([4,5,6,2,1,3])

#Função recursiva
def dobrar_lencol(lencol, gaveta):
    if lencol <= gaveta:
        return 0
    else:
        return 1 + dobrar_lencol(lencol / 2, gaveta)

print(dobrar_lencol(200, 25))

