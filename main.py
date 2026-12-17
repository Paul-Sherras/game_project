import pygame
from states.main_menu import TitleScreen



pygame.init()
screen = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption("RPG Game")
clock = pygame.time.Clock()

menu = TitleScreen()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        menu.handle_event(event)

    menu.draw(screen)
    pygame.display.flip()
    clock.tick(60)


pygame.quit()