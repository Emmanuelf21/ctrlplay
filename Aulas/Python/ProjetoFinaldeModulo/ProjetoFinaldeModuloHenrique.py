import pygame
import random
import os

pygame.init()

# 🖥️ Tela cheia
tela = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
largura, altura = tela.get_size()
pygame.display.set_caption("Flappy Ball")

# 🎨 Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
AZUL = (0, 150, 255)
VERDE = (0, 200, 0)      
LARANJA = (255, 140, 0)   

# 🔤 Fonte
tamanho_fonte = 48
fonte = pygame.font.SysFont(None, tamanho_fonte)

# ⏱️ Relógio para controlar FPS
clock = pygame.time.Clock()
fps = 60

# 🏆 Arquivo de recorde
arquivo_recorde = "recorde.txt"
if not os.path.exists(arquivo_recorde):
    with open(arquivo_recorde, "w") as f:
        f.write("0")

# 📖 Funções de recorde
def ler_recorde():
    with open(arquivo_recorde, "r") as f:
        return int(f.read())

def salvar_recorde(pontos):
    if pontos > ler_recorde():
        with open(arquivo_recorde, "w") as f:
            f.write(str(pontos))

# 📝 Função para mostrar várias linhas de texto com espaçamento
def mostrar_linhas(textos, y_inicial, espaco=60, cor=BRANCO):
    for i, texto in enumerate(textos):
        render = fonte.render(texto, True, cor)
        x = largura // 2 - render.get_width() // 2
        y = y_inicial + i * espaco
        tela.blit(render, (x, y))

# 📋 Menu principal
def menu():
    while True:
        tela.fill(PRETO)
        mostrar_linhas([
            "Flappy Ball",
            "1 - Jogar",
            "2 - Ver Recorde",
            "3 - Sair"
        ], altura // 4)
        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_1:
                    return "jogar"
                elif evento.key == pygame.K_2:
                    return "recorde"
                elif evento.key == pygame.K_3:
                    pygame.quit()
                    exit()

# 🏅 Tela de recorde
def mostrar_recorde():
    while True:
        tela.fill(PRETO)
        mostrar_linhas([
            f"Recorde: {ler_recorde()}",
            "Pressione R para voltar"
        ], altura // 2 - 30)
        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_r:
                return "menu"

# ⏳ Contagem regressiva antes do jogo começar
def contagem_regressiva():
    for i in range(3, 0, -1):
        tela.fill(PRETO)
        mostrar_linhas([str(i)], altura // 2)
        pygame.display.update()
        pygame.time.wait(1000)

# 💀 Tela de game over
def tela_game_over(pontos):
    salvar_recorde(pontos)
    while True:
        tela.fill(PRETO)
        mostrar_linhas([
            "Game Over",
            f"Pontos: {pontos}",
            "Pressione ESPAÇO para voltar ao menu"
        ], altura // 2 - 60)
        pygame.display.update()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                return "menu"

# 🎮 Função principal do jogo
def jogar():
    # 🐦 Posição e física do pássaro
    x_bird = largura // 4
    y_bird = altura // 2
    velocidade = 0
    pulo = -8
    gravidade = 0.5
    raio = 30

    # 🧱 Tubos
    tubos = []
    pontuacao = 0
    largura_tubo = 80
    altura_tubo = 220
    distancia_tubos = 400
    velocidade_tubo = 4

    # 🧱 Função para criar novos tubos
    def criar_tubo():
        topo = random.randint(100, altura - altura_tubo - 100)
        tubos.append({"x": largura, "topo": topo, "pontuado": False})

    contagem_regressiva()
    rodando = True
    while rodando:
        tela.fill(AZUL)

        # 🎮 Controles
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                velocidade = pulo

        # 🐦 Atualiza posição do pássaro
        velocidade += gravidade
        y_bird += velocidade

        # 🐦 Desenha pássaro com contorno
        pygame.draw.circle(tela, LARANJA, (x_bird, int(y_bird)), raio)
        pygame.draw.circle(tela, PRETO, (x_bird, int(y_bird)), raio, 3)

        # 🧱 Verifica se saiu da tela
        if y_bird < 0 or y_bird > altura:
            rodando = False

        # 🧱 Cria novos tubos
        if len(tubos) == 0 or tubos[-1]["x"] < largura - distancia_tubos:
            criar_tubo()

        novos_tubos = []
        for tubo in tubos:
            tubo["x"] -= velocidade_tubo

            # 🧱 Desenha tubos com contorno
            corpo_topo = pygame.Rect(tubo["x"], 0, largura_tubo, tubo["topo"])
            corpo_base = pygame.Rect(tubo["x"], tubo["topo"] + altura_tubo, largura_tubo, altura)

            pygame.draw.rect(tela, VERDE, corpo_topo)
            pygame.draw.rect(tela, VERDE, corpo_base)
            pygame.draw.rect(tela, PRETO, corpo_topo, 3)
            pygame.draw.rect(tela, PRETO, corpo_base, 3)

            # 💥 Colisão
            if x_bird + raio > tubo["x"] and x_bird - raio < tubo["x"] + largura_tubo:
                if y_bird - raio < tubo["topo"] or y_bird + raio > tubo["topo"] + altura_tubo:
                    rodando = False

            # 🏆 Pontuação
            if not tubo["pontuado"] and tubo["x"] + largura_tubo < x_bird:
                pontuacao += 1
                tubo["pontuado"] = True

            # 🧹 Remove tubos fora da tela
            if tubo["x"] + largura_tubo > 0:
                novos_tubos.append(tubo)
        tubos = novos_tubos

        # 🧾 Exibe pontuação
        texto = fonte.render(f"Pontos: {pontuacao}", True, PRETO)
        tela.blit(texto, (20, 20))

        pygame.display.update()
        clock.tick(fps)

    return tela_game_over(pontuacao)

# 🔁 Loop principal do jogo
estado = "menu"
while True:
    if estado == "menu":
        estado = menu()
    elif estado == "recorde":
        estado = mostrar_recorde()
    elif estado == "jogar":
        estado = jogar()