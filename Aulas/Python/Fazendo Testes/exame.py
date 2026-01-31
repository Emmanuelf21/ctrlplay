class Prova:

    def __init__(self):
        self.questoes = []
        self.respostas = []

    def mostra_questoes(self):
        print(self.questoes)

    def mostra_respostas(self):
        print(self.questoes)

    def armazena_questao_resposta(self,novaquestao,novaresposta):
        self.questoes.append(novaquestao)
        self.respostas.append(novaresposta) 