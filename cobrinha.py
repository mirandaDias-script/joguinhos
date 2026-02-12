import pygame
import random
import sys

# Inicialização
pygame.init()

# Configurações
LARGURA = 800
ALTURA = 400
TAMANHO_BLOCO = 20
FPS = 12

# Cores
FUNDO = (18, 24, 32)
GRID = (30, 40, 55)
COBRA = (180, 0, 255)
COMIDA = (255, 60, 60)

# Tela
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Infinite")
clock = pygame.time.Clock()

# Função para desenhar grid
def desenhar_grid():
    for x in range(0, LARGURA, TAMANHO_BLOCO):
        for y in range(0, ALTURA, TAMANHO_BLOCO):
            rect = pygame.Rect(x, y, TAMANHO_BLOCO, TAMANHO_BLOCO)
            pygame.draw.rect(tela, GRID, rect, 1)

# Criar comida
def gerar_comida():
    x = random.randint(0, (LARGURA // TAMANHO_BLOCO) - 1) * TAMANHO_BLOCO
    y = random.randint(0, (ALTURA // TAMANHO_BLOCO) - 1) * TAMANHO_BLOCO
    return x, y

# Inicialização da cobra
cobra = [(100, 100)]
direcao = (TAMANHO_BLOCO, 0)
comida = gerar_comida()

# Loop infinito
while True:
    clock.tick(FPS)

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

            if evento.key == pygame.K_UP:
                direcao = (0, -TAMANHO_BLOCO)
            if evento.key == pygame.K_DOWN:
                direcao = (0, TAMANHO_BLOCO)
            if evento.key == pygame.K_LEFT:
                direcao = (-TAMANHO_BLOCO, 0)
            if evento.key == pygame.K_RIGHT:
                direcao = (TAMANHO_BLOCO, 0)

    # Movimento
    cabeca = (cobra[0][0] + direcao[0], cobra[0][1] + direcao[1])

    # Sistema infinito (passa pelas paredes)
    cabeca = (
        cabeca[0] % LARGURA,
        cabeca[1] % ALTURA
    )

    cobra.insert(0, cabeca)

    # Comer comida
    if cabeca == comida:
        comida = gerar_comida()
    else:
        cobra.pop()

    # Desenhar
    tela.fill(FUNDO)
    desenhar_grid()

    for parte in cobra:
        pygame.draw.rect(tela, COBRA, (*parte, TAMANHO_BLOCO, TAMANHO_BLOCO), border_radius=4)

    pygame.draw.rect(tela, COMIDA, (*comida, TAMANHO_BLOCO, TAMANHO_BLOCO), border_radius=4)

    pygame.display.update()
