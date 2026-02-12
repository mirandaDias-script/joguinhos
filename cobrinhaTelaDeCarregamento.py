import pygame
import random
import sys

pygame.init()

# Configurações
LARGURA = 800
ALTURA = 400
TAMANHO = 20
FPS = 15

FUNDO = (18, 24, 32)
GRID = (30, 40, 55)
COBRA_COR = (180, 0, 255)
COMIDA_COR = (255, 70, 70)

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Loading Mode")
clock = pygame.time.Clock()

def desenhar_grid():
    for x in range(0, LARGURA, TAMANHO):
        for y in range(0, ALTURA, TAMANHO):
            pygame.draw.rect(tela, GRID, (x, y, TAMANHO, TAMANHO), 1)

def gerar_comida():
    x = random.randint(0, (LARGURA // TAMANHO) - 1) * TAMANHO
    y = random.randint(0, (ALTURA // TAMANHO) - 1) * TAMANHO
    return (x, y)

cobra = [(200, 200)]
comida = gerar_comida()

while True:
    clock.tick(FPS)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

    # IA simples: vai na direção da comida
    cabeca_x, cabeca_y = cobra[0]
    comida_x, comida_y = comida

    if cabeca_x < comida_x:
        direcao = (TAMANHO, 0)
    elif cabeca_x > comida_x:
        direcao = (-TAMANHO, 0)
    elif cabeca_y < comida_y:
        direcao = (0, TAMANHO)
    else:
        direcao = (0, -TAMANHO)

    nova_cabeca = (
        (cabeca_x + direcao[0]) % LARGURA,
        (cabeca_y + direcao[1]) % ALTURA
    )

    cobra.insert(0, nova_cabeca)

    if nova_cabeca == comida:
        comida = gerar_comida()
    else:
        cobra.pop()

    # Desenho
    tela.fill(FUNDO)
    desenhar_grid()

    for parte in cobra:
        pygame.draw.rect(tela, COBRA_COR, (*parte, TAMANHO, TAMANHO), border_radius=4)

    pygame.draw.rect(tela, COMIDA_COR, (*comida, TAMANHO, TAMANHO), border_radius=4)

    pygame.display.update()
