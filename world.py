import pygame
from settings import tile_size, WIDTH
from tile import Tile
from trap import Trap
from goal import Goal
from player import Player
from game import Game
from coin import Coin

class World:
    def __init__(self, world_data, screen, max_levels, current_level_index):
        self.screen = screen
        self._setup_world(world_data)
        self.world_shift = 0
        self.game = Game(self.screen, max_levels, current_level_index)

    def _setup_world(self, layout):
        self.tiles = pygame.sprite.Group()
        self.traps = pygame.sprite.Group()
        self.player = pygame.sprite.GroupSingle()
        self.goal = pygame.sprite.GroupSingle()
        self.coins = pygame.sprite.Group()

        for row_index, row in enumerate(layout):
            for col_index, cell in enumerate(row):
                x, y = col_index * tile_size, row_index * tile_size
                if cell == "X":
                    tile = Tile((x, y), tile_size)
                    self.tiles.add(tile)
                elif cell == "t":
                    trap = Trap((x, y), tile_size)
                    self.traps.add(trap)
                elif cell == "P":
                    player_sprite = Player((x, y))
                    self.player.add(player_sprite)
                elif cell == "G":
                    goal_sprite = Goal((x, y), tile_size)
                    self.goal.add(goal_sprite)
                elif cell == "C":
                    coin_sprite = Coin((x,y), tile_size)
                    self.coins.add(coin_sprite)

    def _scroll_x(self):
        player = self.player.sprite
        player_x = player.rect.centerx
        direction_x = player.direction.x

        if player_x < WIDTH // 4 and direction_x < 0:
            self.world_shift = 5
            player.speed = 0
        elif player_x > WIDTH - (WIDTH // 4) and direction_x > 0:
            self.world_shift = -5
            player.speed = 0
        else:
            self.world_shift = 0
            player.speed = 5

    def _horizontal_movement_collision(self):
        player = self.player.sprite
        player.rect.x += player.direction.x * player.speed

        for sprite in self.tiles.sprites():
            if sprite.rect.colliderect(player.rect):
                if player.direction.x < 0:
                    player.rect.left = sprite.rect.right
                elif player.direction.x > 0:
                    player.rect.right = sprite.rect.left

    def _vertical_movement_collision(self):
        player = self.player.sprite
        player.apply_gravity()

        for sprite in self.tiles.sprites():
            if sprite.rect.colliderect(player.rect):
                if player.direction.y > 0:
                    player.rect.bottom = sprite.rect.top
                    player.direction.y = 0
                    player.on_ground = True
                elif player.direction.y < 0:
                    player.rect.top = sprite.rect.bottom
                    player.direction.y = 0
                    player.on_ceiling = True
        
        if player.on_ground and (player.direction.y < 0 or player.direction.y > 1):
            player.on_ground = False
        if player.on_ceiling and player.direction.y > 0:
            player.on_ceiling = False

    def _handle_traps(self):
        player = self.player.sprite
        if pygame.sprite.spritecollide(player, self.traps, False, pygame.sprite.collide_mask):
            player.get_damage()

    def _handle_coin_collection(self):
        player = self.player.sprite
        collided_coins = pygame.sprite.spritecollide(player, self.coins, True)
        if collided_coins:
            self.game.play_coin_sound()
            player.coins += len(collided_coins)

    def update(self, player_event):
        self.tiles.update(self.world_shift)
        self.tiles.draw(self.screen)

        self.traps.update(self.world_shift)
        self.traps.draw(self.screen)

        self.goal.update(self.world_shift)
        self.goal.draw(self.screen)
        
        self.coins.update(self.world_shift)
        self.coins.draw(self.screen)
        
        self.player.update(player_event)
        self._scroll_x()
        self._horizontal_movement_collision()
        self._vertical_movement_collision()
        self._handle_traps()
        self._handle_coin_collection()
        
        self.game.show_life(self.player.sprite)
        self.game.show_coins(self.player.sprite)
        
        self.player.draw(self.screen)

        return self.game.game_state(self.player.sprite, self.goal.sprite)

