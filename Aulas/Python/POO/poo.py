class A():
    a = 1#atributo publico
    __b = 2#atributo prrivado a class A

class B(A):
    __c = 3#atributo privado a B

    def __init__(self):
        print(self.a)
        print(self.__c)

a = A()
print(a.a) #imprime 1

b = B()
print(b.__b) #erro, pois __b é privado a class A
print(b.__c) #erro, __c é um atributo privado, somente chamado pela classe

class Animal():
    def __init__(self):
        print("Animal Criado")

    def oquesou(self):
        print('Animal')

    def come(self):
        print('Comendo')

class Cachorro(Animal):
    def __init__(self):
        Animal.__init__(self)
        print('Cachorro Criado')

    def oquesou(self):
        print("Cachorro")

    def Late(self):
        print('Auau!')

#executando o metodo __init__() de cachorro
c = Cachorro()

#oquesou() de cachorro substitui oquesou() de animal
c.oquesou()

#herda de animal o metodo come
c.come()

#cachorro é uma extensão de animal e possui metodos proprios
c.Late()

class AnimalSelvagem():
    def mover(self):
        print("estou correndo")

    def come(self):
        print('comendo')

class AnimalDomestico():
    def mover():
        print('estou andando')

    def getDono(self):
        return self.dono

class Cachorro(AnimalSelvagem, AnimalDomestico):
    def __init__(self,dono):
        self.dono = dono

    def late(self):
        print('Auau')

c = Cachorro('Luis')

print(c.getDono())
c.come()
c.late()
c.mover()

