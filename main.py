import pygame
from states.main_menu import TitleScreen
from states.exploration import ExplorationState

pygame.init()
screen = pygame.display.set_mode((1920, 1080), pygame.SCALED, vsync=1)
pygame.display.set_caption("RPG Game")
clock = pygame.time.Clock()

current_state = TitleScreen()

running = True
while running:
    # Uncapped tick lets vsync=1 pace the frames cleanly
    dt = min(clock.tick() / 1000.0, 0.05)



    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        action = current_state.handle_event(event)
        if action == "START":
            current_state = ExplorationState()

    current_state.update(dt)
    current_state.draw(screen)
    pygame.display.flip()

pygame.quit()
