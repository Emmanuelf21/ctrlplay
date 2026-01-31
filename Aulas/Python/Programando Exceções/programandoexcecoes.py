#print('Ctrl+Play)
      

x = input("Digite um numero: ")
y = input("Digite outro numero: ")

print(int(x)/int(y))

try:
    f = open('arquivo.txt','w')
    f.write('tente escrever isso')

except IOError:
    #Isso Só irá verificar se há uma exceção ioerror e,
    #em seguida, executar esta declaração de impressão
    print("Nao foi possivel localizar o arquivo")

else:
    print("Texto escrito com sucesso!")
    f.close

try:
    f = open('arquivo.txt','r')
    f.write('tente escrever isso')

except IOError:
    #Isso Só irá verificar se há uma exceção ioerror e,
    #em seguida, executar esta declaração de impressão
    print("Nao foi possivel localizar o arquivo")

else:
    print("Texto escrito com sucesso!")
    f.close

try:
    f = open('arquivo','w')
    f.write('tente escrever isso')
finally:
    print("sempre executa os comandos do bloco finally")

def pergunta_numero():
    try:
        val = int(input("Entre um inteiro: "))
    except:
        print("Parece que voce nao digitou um inteiro")
    finally:
        print("Executei!!!")

pergunta_numero()

def pergunta_numero():
    numero = 1
    while True:
        try:
            val = int(input("Por favor digite um numero inteiro: "))
        except:
            print("Parece que voce nao digitou um numero inteiro!")
            continue
        else:
            print("Muito bem!")
            break
        finally:
            print("Tentativa numero: ",numero)
            numero = numero + 1

    print(val)

pergunta_numero()
    