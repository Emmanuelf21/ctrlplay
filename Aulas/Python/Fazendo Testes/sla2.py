import unittest
from exame import Prova

class provatest(unittest.TestCase):

    def setUp(self):
        self.questao = "O que aprendem os alunos da Ctrl+Play?"
        self.resposta = "Programação, Robótica e muito mais"
        self.p = Prova()
        self.p.armazena_questao_resposta(self.questao, self.resposta)

    def test_armazenaquestao(self):
        p = Prova()
        p.armazena_questao_resposta("O que aprendem os alunos da Ctrl+Play?", "")
        self.assertIn("O que aprendem os alunos da Ctrl+Play?", p.questoes)

    def test_armazenaresposta(self):
        p = Prova()
        p.armazena_questao_resposta("", "Programação, Robótica e muito mais")
        self.assertIn("Programação, Robótica e muito mais", p.respostas)

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)
