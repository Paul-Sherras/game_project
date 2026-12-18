from pathlib import Path
import pygame

pygame.init()

OUTPUT_DIR = Path("assets/sprites")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PALETTE = {
    ".": (0, 0, 0, 0),          # Transparent
    "H": (122, 134, 154, 255),  # Cold moonlight highlight
    "B": (90, 100, 115, 255),   # Base stone
    "S": (59, 66, 77, 255),     # Mortar / shadow
    "D": (30, 34, 41, 255),     # Deep noir seam
    "F1": (40, 45, 50, 255),    # Cobblestone base
    "F2": (48, 54, 60, 255),    # Cobblestone highlight
    "F3": (31, 35, 39, 255),    # Cobblestone crack
    "G": (210, 160, 40, 255),   # Brass / gold trim
    "W": (102, 68, 44, 255),    # Dark oak wood
    "W2": (74, 48, 30, 255),    # Deep timber beam
    "P": (185, 175, 158, 255),  # Weathered Bavarian plaster
    "T1": (118, 42, 42, 255),   # Slate/terracotta roof dark
    "T2": (148, 56, 52, 255),   # Roof shingle highlight
    "GR1": (26, 38, 34, 255),   # Dark alpine grass
    "GR2": (34, 50, 44, 255),   # Grass blade highlight
    "R": (230, 72, 46, 255),    # Ember outer
    "Y": (250, 204, 21, 255),   # Flame / lantern core
    "C": (56, 189, 248, 255),   # Relic glow
}

SPRITES = {
    "wall.png": [
        "H H H H H H H D H H H H H H H H",
        "B B B B B B B D B B B B B B B B",
        "B B B B B B B D B B B B B B B B",
        "B B B S B B B D B B B B B B B B",
        "B B B B B B B D B B B S B B B B",
        "B B B B B B B D B B B B B B B B",
        "S S S S S S S D S S S S S S S S",
        "D D D D D D D D D D D D D D D D",
        "H H H H H H H H H H H H H H H D",
        "B B B B B B B B B B B B B B B D",
        "B B B B B B B B B B B B B B B D",
        "B B B B B S B B B B B B B B B D",
        "B B B B B B B B B B B B S S B D",
        "B B B B B B B B B B B B B B B D",
        "S S S S S S S S S S S S S S S D",
        "D D D D D D D D D D D D D D D D",
    ],
    "floor.png": [
        "F1 F1 F1 F3 F1 F1 F1 F1 F1 F1 F3 F1 F1 F1 F1 F1",
        "F1 F2 F1 F3 F1 F1 F2 F1 F1 F1 F3 F1 F2 F1 F1 F1",
        "F1 F1 F1 F3 F1 F1 F1 F1 F1 F1 F3 F1 F1 F1 F1 F1",
        "F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3",
        "F1 F1 F1 F1 F1 F1 F3 F1 F1 F1 F1 F1 F1 F3 F1 F1",
        "F1 F1 F2 F1 F1 F1 F3 F1 F2 F1 F1 F1 F1 F3 F1 F1",
        "F1 F1 F1 F1 F1 F1 F3 F1 F1 F1 F1 F1 F1 F3 F1 F1",
        "F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3",
        "F1 F1 F3 F1 F1 F1 F1 F1 F1 F3 F1 F1 F1 F1 F1 F1",
        "F1 F1 F3 F1 F2 F1 F1 F1 F1 F3 F1 F1 F2 F1 F1 F1",
        "F1 F1 F3 F1 F1 F1 F1 F1 F1 F3 F1 F1 F1 F1 F1 F1",
        "F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3",
        "F1 F1 F1 F1 F1 F3 F1 F1 F1 F1 F1 F1 F3 F1 F1 F1",
        "F1 F2 F1 F1 F1 F3 F1 F1 F2 F1 F1 F1 F3 F1 F2 F1",
        "F1 F1 F1 F1 F1 F3 F1 F1 F1 F1 F1 F1 F3 F1 F1 F1",
        "F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3 F3",
    ],
    "grass.png": [
        "GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR2 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR2 GR1 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR2 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR2 GR1 GR1",
        "GR1 GR1 GR1 GR1 GR1 GR2 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR2 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR1 GR2 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR2 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR2 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR2 GR1 GR1 GR1",
        "GR1 GR2 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR1 GR1 GR1 GR2 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR2 GR1",
        "GR1 GR1 GR1 GR1 GR2 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR2 GR1 GR1 GR1 GR1 GR1 GR1",
        "GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1 GR1",
    ],
    "roof.png": [
        "T2 T2 T2 D T2 T2 T2 D T2 T2 T2 D T2 T2 T2 D",
        "T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D",
        "T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D",
        "D D D D D D D D D D D D D D D D",
        "T2 D T2 T2 T2 D T2 T2 T2 D T2 T2 T2 D T2 T2",
        "T1 D T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D T1 T1",
        "T1 D T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D T1 T1",
        "D D D D D D D D D D D D D D D D",
        "T2 T2 T2 D T2 T2 T2 D T2 T2 T2 D T2 T2 T2 D",
        "T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D",
        "T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D",
        "D D D D D D D D D D D D D D D D",
        "T2 D T2 T2 T2 D T2 T2 T2 D T2 T2 T2 D T2 T2",
        "T1 D T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D T1 T1",
        "T1 D T1 T1 T1 D T1 T1 T1 D T1 T1 T1 D T1 T1",
        "D D D D D D D D D D D D D D D D",
    ],
    "timber.png": [
        "W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2",
        "W2 P P P P P P W2 W2 P P P P P P W2",
        "W2 P W2 P P P P W2 W2 P P P P W2 P W2",
        "W2 P P W2 P P P W2 W2 P P P W2 P P W2",
        "W2 P P P W2 P P W2 W2 P P W2 P P P W2",
        "W2 P P P P W2 P W2 W2 P W2 P P P P W2",
        "W2 P P P P P P W2 W2 P P P P P P W2",
        "W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2",
        "W2 P P P P P P W2 W2 P P P P P P W2",
        "W2 P P Y Y P P W2 W2 P P Y Y P P W2",
        "W2 P P Y Y P P W2 W2 P P Y Y P P W2",
        "W2 P P P P P P W2 W2 P P P P P P W2",
        "W2 P P P P P P W2 W2 P P P P P P W2",
        "S S S S S S S S S S S S S S S S",
        "B B B D B B B B B B B D B B B B",
        "D D D D D D D D D D D D D D D D",
    ],
    "door.png": [
        "W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2 W2",
        "W2 W2 W W W W W W W W W W W W W2 W2",
        "W2 W W W2 W W W W W W W W W2 W W W2",
        "W2 W W W2 W W W W W W W W W2 W W W2",
        "W2 W W W2 W W Y Y Y Y W W W2 W W W2",
        "W2 W W W2 W W Y Y Y Y W W W2 W W W2",
        "W2 W W W2 W W W W W W W W W2 W W W2",
        "W2 W W W2 W W W W W W W W W2 W W W2",
        "W2 W W W2 W W W W W W G G W2 W W W2",
        "W2 W W W2 W W W W W W G G W2 W W W2",
        "W2 W W W2 W W W W W W W W W2 W W W2",
        "W2 W W W2 W W W W W W W W W2 W W W2",
        "W2 W W W2 W W W W W W W W W2 W W W2",
        "W2 W W W2 W W W W W W W W W2 W W W2",
        "S S S S S S S S S S S S S S S S",
        "D D D D D D D D D D D D D D D D",
    ],
    "chest.png": [
        ". . . . . . . . . . . . . . . .",
        ". . . . . . . . . . . . . . . .",
        ". . G G G G G G G G G G G G . .",
        ". G W W W W W W W W W W W W G .",
        ". G W G G G G G G G G G G W G .",
        ". G W W W W W W W W W W W W G .",
        ". G G G G G G G G G G G G G G .",
        ". G W W W W G Y Y G W W W W G .",
        ". G W W W W G G G G W W W W G .",
        ". G W W W W W W W W W W W W G .",
        ". G W W W W W W W W W W W W G .",
        ". G G G G G G G G G G G G G G .",
        ". D D D D D D D D D D D D D D .",
        ". . . . . . . . . . . . . . . .",
        ". . . . . . . . . . . . . . . .",
        ". . . . . . . . . . . . . . . .",
    ],
    "fire.png": [
        ". . . . . . . R . . . . . . . .",
        ". . . . . . R R . . . . . . . .",
        ". . . . . R R R . R . . . . . .",
        ". . . . R R R R R R . . . . . .",
        ". . . . R R R Y R R R . . . . .",
        ". . . R R R Y Y Y R R R . . . .",
        ". . . R R Y Y Y Y Y R R . . . .",
        ". . R R R Y Y Y Y Y R R R . . .",
        ". . R R Y Y Y Y Y Y Y R R . . .",
        ". . R R Y Y Y Y Y Y Y R R . . .",
        ". . . R R Y Y Y Y Y R R . . . .",
        ". . . R R R Y Y Y R R R . . . .",
        ". . . . D D D D D D D . . . . .",
        ". . . D D D D D D D D D . . . .",
        ". . . . . . . . . . . . . . . .",
        ". . . . . . . . . . . . . . . .",
    ],
    "relic.png": [
        ". . . . . . . . . . . . . . . .",
        ". . . . . . . C C . . . . . . .",
        ". . . . . . C C C C . . . . . .",
        ". . . . . C C Y Y C C . . . . .",
        ". . . . C C Y Y Y Y C C . . . .",
        ". . . C C Y Y Y Y Y Y C C . . .",
        ". . . . C C Y Y Y Y C C . . . .",
        ". . . . . C C Y Y C C . . . . .",
        ". . . . . . C C C C . . . . . .",
        ". . . . . . . C C . . . . . . .",
        ". . . . . G G G G G G . . . . .",
        ". . . . G G G G G G G G . . . .",
        ". . . D D D D D D D D D D . . .",
        ". . . . . . . . . . . . . . . .",
        ". . . . . . . . . . . . . . . .",
        ". . . . . . . . . . . . . . . .",
    ],
}

def build_sprites():
    for filename, grid in SPRITES.items():
        surface = pygame.Surface((16, 16), pygame.SRCALPHA)
        for y, row in enumerate(grid):
            for x, token in enumerate(row.split()):
                surface.set_at((x, y), PALETTE[token])
        out_path = OUTPUT_DIR / filename
        pygame.image.save(surface, out_path)
        print(f"Generated {out_path}")

if __name__ == "__main__":
    build_sprites()
    pygame.quit()
