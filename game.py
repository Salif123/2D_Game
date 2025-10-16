import pygame
from settings import HEIGHT, WIDTH

pygame.font.init()
pygame.mixer.init()

# Load sounds
gameover_sound = pygame.mixer.Sound('sounds/gameover.wav')
win_sound = pygame.mixer.Sound('sounds/win.wav')
coin_sound = pygame.mixer.Sound('sounds/coin.wav')
level_complete_sound = pygame.mixer.Sound('sounds/level_complete.wav')

class Game:
    def __init__(self, screen, max_levels, current_level_index):
        self.screen = screen
        self.font = pygame.font.SysFont("impact", 70)
        self.message_color = pygame.Color("darkorange")
        
        # UI setup
        self.ui_font = pygame.font.SysFont("arial", 25)
        self.ui_color = pygame.Color("white")
        
        # Level tracking
        self.max_levels = max_levels
        self.current_level_index = current_level_index

    def _game_lose(self, player):
        if not player.game_over:
            gameover_sound.play()
        player.game_over = True
        message = self.font.render('You Lose...', True, self.message_color)
        self.screen.blit(message, (WIDTH // 2 - message.get_width() // 2, 70))

    def _game_win(self, player):
        if not player.win:
            win_sound.play()
        player.game_over = True
        player.win = True
        message = self.font.render('You Win!!', True, self.message_color)
        self.screen.blit(message, (WIDTH // 2 - message.get_width() // 2, 70))

    def game_state(self, player, goal):
        if player.life <= 0 or player.rect.y >= HEIGHT:
            self._game_lose(player)
            return 'game_over'
        # Check if the goal sprite exists and if the player is colliding with its rect
        elif goal and player.rect.colliderect(goal.rect):
            # If this is not the last level, signal to change levels
            if self.current_level_index < self.max_levels - 1:
                level_complete_sound.play()
                # Display the "Level Complete!" message
                message = self.font.render('Level Complete!', True, self.message_color)
                self.screen.blit(message, (WIDTH // 2 - message.get_width() // 2, 70))
                pygame.display.update()
                pygame.time.wait(2000) # Pause for 2 seconds to show the message

                return 'level_complete'
            # If this IS the last level, the player wins the game
            else:
                self._game_win(player)
                return 'game_won'
        
        # If nothing else happens, the game is still playing
        return 'playing'

    def show_life(self, player):
        life_size = 30
        img_path = "assets/life/life.png"
        life_image = pygame.image.load(img_path).convert_alpha()
        life_image = pygame.transform.scale(life_image, (life_size, life_size))
        
        margin = 10
        for i in range(player.life):
            self.screen.blit(life_image, (margin + i * (life_size + 5), margin))
            
    def show_coins(self, player):
        coin_img_path = "assets/coins/coin.png"
        coin_image = pygame.image.load(coin_img_path).convert_alpha()
        coin_image = pygame.transform.scale(coin_image, (25, 25))
        self.screen.blit(coin_image, (15, 50))
        
        coin_count_surf = self.ui_font.render(f'x {player.coins}', True, self.ui_color)
        self.screen.blit(coin_count_surf, (45, 50))

    def play_coin_sound(self):
        coin_sound.play()

