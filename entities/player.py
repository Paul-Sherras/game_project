from pathlib import Path
import pygame


class Player:
    def __init__(self, x, y):
        # Keep a compact 30x30 hitbox for smooth movement through 64x64 doorways
        self.rect = pygame.Rect(x, y, 30, 30)
        self.pos = pygame.math.Vector2(x, y)
        self.speed = 150

        # Animation state
        self.facing = "down"
        self.anim_timer = 0.0
        self.anim_interval = 0.16  # Seconds per walk frame
        self.frame_index = 0

        # Load & scale sprites (using nearest-neighbor scale to keep pixel art crisp)
        self.sprite_size = (44, 60)
        self.animations = self._load_animations()
        self.current_image = self.animations["down"]["idle"]

    def _load_sprite(self, filename):
        path = Path("assets/sprites") / filename
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.scale(img, self.sprite_size)

    def _load_animations(self):
        return {
            "down": {
                "idle": self._load_sprite("forward_static.png"),
                "walk": [
                    self._load_sprite("forward_1.png"),
                    self._load_sprite("forward_2.png"),
                ],
            },
            "up": {
                "idle": self._load_sprite("back_1.png"),
                "walk": [
                    self._load_sprite("back_2.png"),
                    self._load_sprite("back_3.png"),
                ],
            },
        }

    def update(self, dt, walls):
        keys = pygame.key.get_pressed()
        direction = pygame.math.Vector2(0, 0)

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            direction.y -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            direction.y += 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            direction.x -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            direction.x += 1

        is_moving = direction.length() > 0
        if is_moving:
            direction = direction.normalize()

            # Update vertical facing direction (keeps current facing when moving purely sideways)
            if direction.y < 0:
                self.facing = "up"
            elif direction.y > 0:
                self.facing = "down"

        # 1. Move and resolve X-axis collisions
        self.pos.x += direction.x * self.speed * dt
        self.rect.x = round(self.pos.x)
        for wall in walls:
            if self.rect.colliderect(wall):
                if direction.x > 0:
                    self.rect.right = wall.left
                elif direction.x < 0:
                    self.rect.left = wall.right
                self.pos.x = self.rect.x

        # 2. Move and resolve Y-axis collisions
        self.pos.y += direction.y * self.speed * dt
        self.rect.y = round(self.pos.y)
        for wall in walls:
            if self.rect.colliderect(wall):
                if direction.y > 0:
                    self.rect.bottom = wall.top
                elif direction.y < 0:
                    self.rect.top = wall.bottom
                self.pos.y = self.rect.y

        # 3. Update animation frame
        if is_moving:
            self.anim_timer += dt
            if self.anim_timer >= self.anim_interval:
                self.anim_timer %= self.anim_interval
                walk_frames = self.animations[self.facing]["walk"]
                self.frame_index = (self.frame_index + 1) % len(walk_frames)
            self.current_image = self.animations[self.facing]["walk"][self.frame_index]
        else:
            self.anim_timer = 0.0
            self.frame_index = 0
            self.current_image = self.animations[self.facing]["idle"]

    def draw(self, screen):
        # Anchor the bottom-center of the sprite to the bottom-center of the hitbox
        sprite_rect = self.current_image.get_rect(midbottom=self.rect.midbottom)
        screen.blit(self.current_image, sprite_rect)
