import pygame
pygame.init()
tela=pygame.display.set_mode((640,480))
pygame.display.set_caption("meu joginho")

rondando= True
while rondando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rondando = False

pygame.quit()