#Classe	A planta, o modelo (ex: como uma casa deve ser)
#Objeto	A casa de verdade construída com a planta
#Atributo	As características (rua, bairro, CEP)
#Método	As ações (mostrar endereço completo)
#__init__	Um jeito de cadastrar informações diferentes para cada casa
class casa():
    rua = 'Blue Street'
    bairro = 'good neighborhood'
    CEP = '123654'
    def enderecocompleto(self):
        return 'Endereco Completo: '+self.rua+ ', '+self.bairro+ ' - CEP: '+self.CEP
numero = 1
print(type(numero))
lista = [1,2,3]
print(type(lista))
casa1 = casa()
print(type(casa1))
print(casa1.CEP)
print(casa1.enderecocompleto())
class Casa():
    def __init__(self,rua,bairro,CEP):
        self.rua = rua
        self.bairro = bairro
        self.CEP = CEP
    def enderecoCompleto(self):
        return 'Endereco Completo: '+self.rua+ ', '+self.bairro+ ' - CEP: '+self.CEP        
#instanciando dois objetos
casa1 = Casa(rua='Blue Street', bairro='Good Neiborhood', CEP="123654")
casa2 = Casa(rua='Street A', bairro='Golden Houses', CEP='123987')
print(casa1.enderecoCompleto())
print(casa2.enderecoCompleto())
casa3 = Casa("Street B", "Central", "123678")
print(casa3.enderecoCompleto())
#Getter: serve para ver o valor de um atributo.
#Setter: serve para mudar o valor de um atributo.
class Livro():
    def __init__(self,titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
    
    def __str__(self):
        return 'Titulo: '+self.titulo+ ', '+self.autor+ ' - paginas: '+str(self.paginas)
    
    def __len__(self):
        return self.paginas
    
    def __del__(self):
        print('Livro Destruido')
#Assim que o livro for instanciado será executado o metodo __init__()
book = Livro('Ctrl+Play!', 'Henrique', 1752)
#metodos especiais
#dispara o metodo __str__()
print(book)
#dispara o metodo __len__()
print(len(book))
#dispara o metodo __del__()
del book
#__init__	Inicializar o objeto quando criado
#__str__	Mostrar o objeto como texto (print)
#__len__	Dizer o tamanho de algo (len())
#__del__	Apagar algo quando o objeto é destruído

