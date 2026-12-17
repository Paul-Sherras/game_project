import pygame

class TitleScreen:
    def __init__(self):
        self.button_font = pygame.font.Font(None, 60)

        self.start_text = self.button_font.render("Start Game", True, ( 255, 255, 255))
        self.start_rect = self.start_text.get_rect(center=(960,500))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:
            if self.start_rect.collidepoint(event.pos):
                print("Start game clicked")

    def draw(self, screen):
        screen.fill((20, 20, 30))

        mouse_pos = pygame.mouse.get_pos()
        if self.start_rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, (70, 70, 100), self.start_rect.inflate(20, 10))

        screen.blit(self.start_text, self.start_rect)