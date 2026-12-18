import pygame
from pathlib import Path
from entities.player import Player
from entities.tile import Tile
from database.db_manager import DatabaseManager

TILE_SIZE = 64
SCREEN_W, SCREEN_H = 1920, 1080
PLAYFIELD_H = 1024

class ExplorationState:
    def __init__(self, map_id="village_square"):
        self.db = DatabaseManager()
        self.tile_defs = self.db.get_tile_types()
        self.sprite_cache = self._load_sprites(self.tile_defs)

        self.hud_font = pygame.font.SysFont("georgia", 24, bold=True)
        self.hint_font = pygame.font.SysFont("monospace", 18)

        self.fade_alpha = 0
        self.fading_out = False
        self.fading_in = False
        self.pending_transition = None
        self.fade_surface = pygame.Surface((SCREEN_W, SCREEN_H))
        self.fade_surface.fill((10, 12, 15))

        self.load_map(map_id)

    def _load_sprites(self, tile_defs):
        cache = {}
        for code, info in tile_defs.items():
            path = info.get("sprite_path")
            if path and Path(path).exists():
                raw_img = pygame.image.load(path).convert_alpha()
                cache[code] = pygame.transform.scale(raw_img, (TILE_SIZE, TILE_SIZE))
        return cache

    def load_map(self, map_id, spawn_override=None):
        self.current_map_id = map_id
        self.tiles = list()
        self.base_tiles = list()
        self.solid_rects = list()

        map_data = self.db.get_map(map_id)
        self.map_name = map_data["name"]
        base_code = map_data["base_tile"]
        base_info = self.tile_defs[base_code]
        base_sprite = self.sprite_cache.get(base_code)

        rows = map_data["layout_text"].splitlines()
        first_row = rows[0]
        map_pixel_w = len(first_row) * TILE_SIZE
        map_pixel_h = len(rows) * TILE_SIZE
        offset_x = (SCREEN_W - map_pixel_w) // 2
        offset_y = (PLAYFIELD_H - map_pixel_h) // 2

        spawn_col, spawn_row = spawn_override or (map_data["spawn_x"], map_data["spawn_y"])
        spawn_px = offset_x + (spawn_col * TILE_SIZE) + (TILE_SIZE // 4)
        spawn_py = offset_y + (spawn_row * TILE_SIZE) + (TILE_SIZE // 4)
        self.player = Player(spawn_px, spawn_py)

        for row_idx, row in enumerate(rows):
            for col_idx, tile_code in enumerate(row):
                x = offset_x + (col_idx * TILE_SIZE)
                y = offset_y + (row_idx * TILE_SIZE)

                if tile_code not in ("W", "R", "T"):
                    self.base_tiles.append(Tile(x, y, TILE_SIZE, base_info, base_sprite))

                if tile_code == base_code:
                    continue

                tile_info = self.tile_defs[tile_code]
                sprite = self.sprite_cache.get(tile_code)
                tile = Tile(x, y, TILE_SIZE, tile_info, sprite, grid_pos=(col_idx, row_idx))

                self.tiles.append(tile)
                if tile.is_solid:
                    self.solid_rects.append(tile.rect)

    def handle_event(self, event):
        if self.fading_out or self.fading_in:
            return

        if event.type == pygame.KEYDOWN and event.key == pygame.K_e:
            reach_box = self.player.rect.inflate(24, 24)
            for tile in self.tiles:
                if tile.is_interactive and tile.is_solid and reach_box.colliderect(tile.rect):
                    tile.interact()

    def update(self, dt):
        if self.fading_out:
            self.fade_alpha = min(255, self.fade_alpha + int(900 * dt))
            if self.fade_alpha >= 255 and self.pending_transition:
                target_map = self.pending_transition["to_map_id"]
                target_spawn = (self.pending_transition["target_x"], self.pending_transition["target_y"])
                self.load_map(target_map, spawn_override=target_spawn)
                self.pending_transition = None
                self.fading_out = False
                self.fading_in = True
            return

        if self.fading_in:
            self.fade_alpha = max(0, self.fade_alpha - int(900 * dt))
            if self.fade_alpha <= 0:
                self.fading_in = False
            return

        self.player.update(dt, self.solid_rects)

        for tile in self.tiles:
            if tile.is_interactive and not tile.is_solid and self.player.rect.colliderect(tile.rect):
                if tile.name == "door":
                    transition = self.db.get_transition(self.current_map_id, tile.grid_x, tile.grid_y)
                    if transition:
                        self.pending_transition = transition
                        self.fading_out = True
                        break
                else:
                    tile.interact()

    def draw(self, screen):
        screen.fill(pygame.Color("#101215"))

        for base in self.base_tiles:
            base.draw(screen)
        for tile in self.tiles:
            tile.draw(screen)
        self.player.draw(screen)

        hud_rect = pygame.Rect(0, PLAYFIELD_H, SCREEN_W, SCREEN_H - PLAYFIELD_H)
        pygame.draw.rect(screen, pygame.Color("#16191E"), hud_rect)
        pygame.draw.line(screen, pygame.Color("#D2A028"), (0, PLAYFIELD_H), (SCREEN_W, PLAYFIELD_H), 2)

        loc_surf = self.hud_font.render(f"LOCATION: {self.map_name.upper()}", True, pygame.Color("#E2E8F0"))
        hint_surf = self.hint_font.render("WASD/Arrows: Move  |  E: Inspect  |  Walk into Doors: Enter/Exit", True, pygame.Color("#94A3B8"))
        screen.blit(loc_surf, (28, PLAYFIELD_H + 14))
        screen.blit(hint_surf, (SCREEN_W - hint_surf.get_width() - 28, PLAYFIELD_H + 18))

        if self.fade_alpha > 0:
            self.fade_surface.set_alpha(self.fade_alpha)
            screen.blit(self.fade_surface, (0, 0))
