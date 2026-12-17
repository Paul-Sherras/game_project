import pygame

class Button:
    def __init__(self, text, font, pos):
        self.text_surface = font.render(text, True, (255, 255, 255))
        self.rect = self.text_surface.get_rect(center=pos)

    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, (70, 70, 100), self.rect.inflate(20, 10))

        screen.blit(self.text_surface, self.rect)

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True
            return False
