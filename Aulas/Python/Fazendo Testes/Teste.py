import unittest
from nome import sobrenomenaordem

class nometest(unittest.TestCase):
    #testes para a função sobrenomenaordem

    def test_sobrenomenaordem(self):

        nomecompleto = sobrenomenaordem('Joao','Madureira','Silva')
        self.assertEqual(nomecompleto, 'Joao Madureira Silva')

    def test_sobrenomenaordem2(self):

        nomecompleto = sobrenomenaordem('José','Dias','Saraiva')
        self.assertEqual(nomecompleto, 'José Dias Saraiva')

    def test_sobrenomeordem3(self):

        nomecompleto = sobrenomenaordem('Joao','Madureira','Silva')

        self.assertEqual(nomecompleto, 'Maria das Flores')

unittest.main(argv=[''], exit=False)

