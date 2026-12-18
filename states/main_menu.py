import pygame
from ui.button import Button


class TitleScreen:
    def __init__(self):
        self.button_font = pygame.font.Font(None, 60)

        self.start_button = Button("Start Game", self.button_font, (960, 500))
        self.options_button = Button("Options", self.button_font, (960, 600))
        self.quit_button = Button("Quit", self.button_font, (960, 700))

    def handle_event(self, event):
        if self.start_button.is_clicked(event):
    # Start new game!
            return "START"

        elif self.options_button.is_clicked(event):
            print("options")
    # Open options!
        elif self.quit_button.is_clicked(event):
            pygame.event.post(pygame.event.Event(pygame.QUIT))
    # Quit game!
                 

    def update(self, dt):
        pass

    
    def draw(self, screen):
        screen.fill((20, 20, 30))
        self.start_button.draw(screen)
        self.options_button.draw(screen)
        self.quit_button.draw(screen)