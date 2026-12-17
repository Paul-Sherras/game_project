import pygame
from states.main_menu import TitleScreen
from states.map_1 import Map1

pygame.init()
screen = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption("RPG Game")
clock = pygame.time.Clock()

current_state = TitleScreen()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        action = current_state.handle_event(event)
        if action == "START":
            current_state = Map1()

    current_state.update()
    current_state.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
