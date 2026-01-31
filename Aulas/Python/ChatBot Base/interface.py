import ProjetoChatbot as pc
from tkinter import *

main_window = Tk()
main_window.title("Dona Maria")
main_window.geometry("500x700")

# FRAME E ENTRADA
frame = Frame(main_window)
frame.grid()

l_identif = Label(frame, text='Insira uma mensagem aqui:')
l_identif.grid(row=0, column=0)

e_mensagem = Entry(frame)
e_mensagem.grid(row=0, column=1)

# LABEL PARA CONVERSA
frame2 = Frame(main_window)
frame2.grid(row=1, column=0)
v = StringVar()
Label(frame2, textvariable=v, wraplength=480, justify=LEFT).grid()

# VARIÁVEIS DE CONTROLE
nome_maquina = 'Maria'
v.set('Qual seu nome?')

entrada_sugestao = False
entrada_nome_usuario = True
nome_usuario = ''
historico_conversa = ''

# FUNÇÃO DO CHATBOT
def roda_Chatbot():
    global entrada_sugestao
    global entrada_nome_usuario
    global historico_conversa
    global nome_usuario

    texto = e_mensagem.get()
    e_mensagem.delete(0, END)  # Limpa a entrada

    if entrada_nome_usuario:
        nome_usuario = texto
        saudacao = pc.saudacao_GUI(nome_maquina)
        historico_conversa = nome_maquina + ': ' + saudacao + '\n'
        v.set(historico_conversa)
        entrada_nome_usuario = False

    else:
        historico_conversa += '\n' + nome_usuario + ': ' + texto
        v.set(historico_conversa)

        if entrada_sugestao:
            pc.salva_sugestao(texto)
            entrada_sugestao = False
            historico_conversa += '\n' + nome_maquina + ': Agora aprendi! Vamos continuar nossa conversa...\n'
            v.set(historico_conversa)
        else:
            resposta = pc.buscaResposta_GUI('Cliente: ' + texto + '\n')
            if resposta == 'Me desculpe, não sei o que falar':
                historico_conversa += '\n' + nome_maquina + ': Me desculpe, não sei o que falar. O que você esperava?\n'
                v.set(historico_conversa)
                entrada_sugestao = True
            else:
                historico_conversa += '\n' + pc.exibeResposta_GUI(texto, resposta, nome_maquina)
                v.set(historico_conversa)

# BOTÃO PARA ENVIAR MENSAGEM
botao_enviar = Button(frame, text='Enviar', command=roda_Chatbot)
botao_enviar.grid(row=0, column=2)

main_window.mainloop()

