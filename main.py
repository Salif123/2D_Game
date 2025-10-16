import pygame, sys
from settings import *
from world import World

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Platformer")

class Platformer:
    def __init__(self, screen, width, height):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.player_event = False
        self.current_level_index = 0
        self.max_levels = len(levels)

        self.bg_img = pygame.image.load('assets/terrain/bg.jpg').convert()
        self.bg_img = pygame.transform.scale(self.bg_img, (width, height))

    def main(self):
        world = World(levels[self.current_level_index], self.screen, self.max_levels, self.current_level_index)
        while True:
            self.screen.blit(self.bg_img, (0, 0))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.player_event = "left"
                    if event.key == pygame.K_RIGHT:
                        self.player_event = "right"
                    if event.key == pygame.K_SPACE:
                        self.player_event = "space"

                elif event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT and self.player_event == "left":
                        self.player_event = False
                    if event.key == pygame.K_RIGHT and self.player_event == "right":
                        self.player_event = False
            
            game_status = world.update(self.player_event)
            
            if game_status == 'level_complete':
                self.current_level_index += 1
                if self.current_level_index < self.max_levels:
                    # Load the next level
                    world = World(levels[self.current_level_index], self.screen, self.max_levels, self.current_level_index)
                
            pygame.display.update()
            self.clock.tick(60)


if __name__ == "__main__":
    play = Platformer(screen, WIDTH, HEIGHT)
    play.main()

