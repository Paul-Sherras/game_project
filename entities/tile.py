import pygame

class Tile:
    def __init__(self, x, y, size, tile_data, sprite=None, grid_pos=(0, 0)):
        self.rect = pygame.Rect(x, y, size, size)
        self.grid_x, self.grid_y = grid_pos
        self.tile_id = tile_data["tile_id"]
        self.name = tile_data["name"]
        self.is_solid = bool(tile_data["is_solid"])
        self.is_interactive = bool(tile_data["is_interactive"])
        self.color = pygame.Color(tile_data["color_hex"])
        self.sprite = sprite
        self.triggered = False

    def interact(self):
        if self.name == "relic" and not self.triggered:
            self.triggered = True
            self.sprite = None
            self.color = pygame.Color("#1E293B")
            print("CLUE FOUND: A charred brass compass—its needle points toward Neuschwanstein.")
        elif self.name == "chest" and not self.triggered:
            self.triggered = True
            print("CHEST OPENED: Found 15 Reichsmarks and a wax-sealed letter.")
        elif self.name == "fire":
            print("OUCH! Watch the brazier flames!")

    def draw(self, screen):
        if self.sprite:
            screen.blit(self.sprite, self.rect)
        else:
            pygame.draw.rect(screen, self.color, self.rect)
