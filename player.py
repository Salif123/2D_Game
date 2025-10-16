import pygame
from support import import_sprite

pygame.mixer.init()

# Load sounds
jump_sound = pygame.mixer.Sound('sounds/jump.wav')
life_lost_sound = pygame.mixer.Sound('sounds/pain.wav')

class Player(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self._import_character_assets()
        self.frame_index = 0
        self.animation_speed = 0.15
        self.image = self.animations["idle"][self.frame_index]
        self.rect = self.image.get_rect(topleft=pos)
        self.mask = pygame.mask.from_surface(self.image)

        # Player movement
        self.direction = pygame.math.Vector2(0, 0)
        self.speed = 5
        self.gravity = 0.8
        self.jump_move = -16

        # Player status
        self.life = 5
        self.coins = 0
        self.game_over = False
        self.win = False
        self.status = "idle"
        self.facing_right = True
        self.on_ground = False
        self.on_ceiling = False
        self.on_left = False
        self.on_right = False
        
        # Damage handling
        self.invincible = False
        self.invincibility_duration = 500 # Time in milliseconds
        self.hurt_time = 0
        self.life_lost_sound_played = False

    def _import_character_assets(self):
        character_path = "assets/player/"
        self.animations = {
            "idle": [], "walk": [], "jump": [],
            "fall": [], "lose": [], "win": []
        }
        for animation in self.animations.keys():
            full_path = character_path + animation
            self.animations[animation] = import_sprite(full_path)

    def _animate(self):
        animation = self.animations[self.status]
        self.frame_index += self.animation_speed
        if self.frame_index >= len(animation):
            self.frame_index = 0
        
        image = animation[int(self.frame_index)]
        image = pygame.transform.scale(image, (35, 50))
        
        if self.facing_right:
            self.image = image
        else:
            self.image = pygame.transform.flip(image, True, False)

        # Re-center the rect to prevent visual jitter
        if self.on_ground:
            self.rect = self.image.get_rect(midbottom = self.rect.midbottom)
        elif self.on_ceiling:
            self.rect = self.image.get_rect(midtop = self.rect.midtop)
        else:
            self.rect = self.image.get_rect(center = self.rect.center)
        
        self.mask = pygame.mask.from_surface(self.image)

    def _get_input(self, player_event):
        if player_event == "right":
            self.direction.x = 1
            self.facing_right = True
        elif player_event == "left":
            self.direction.x = -1
            self.facing_right = False
        else:
            self.direction.x = 0

    def _get_status(self):
        if self.direction.y < 0:
            self.status = "jump"
        elif self.direction.y > self.gravity + 0.1: # Check against gravity
            self.status = "fall"
        elif self.direction.x != 0:
            self.status = "walk"
        else:
            self.status = "idle"

    def apply_gravity(self):
        self.direction.y += self.gravity
        self.rect.y += self.direction.y

    def jump(self):
        self.direction.y = self.jump_move
        jump_sound.play()

    def get_damage(self):
        if not self.invincible:
            life_lost_sound.play()
            self.life -= 1
            self.invincible = True
            self.hurt_time = pygame.time.get_ticks()

    def invincibility_timer(self):
        if self.invincible:
            current_time = pygame.time.get_ticks()
            if current_time - self.hurt_time >= self.invincibility_duration:
                self.invincible = False

    def update(self, player_event):
        self._get_input(player_event)
        
        if self.life > 0 and not self.game_over:
            if player_event == "space" and self.on_ground:
                self.jump()
        elif self.game_over and self.win:
            self.status = "win"
            self.direction.x = 0
        else:
            self.status = "lose"
            self.direction.x = 0
            
        self._get_status()
        self._animate()
        self.invincibility_timer()

