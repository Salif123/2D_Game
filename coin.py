import pygame

class Coin(pygame.sprite.Sprite):
    def __init__(self, pos, size):
        super().__init__()
        # Load a coin image. Make sure you have this file in the specified path.
        # The .convert_alpha() is important for images with transparency.
        self.image = pygame.image.load('assets/coins/coin.png').convert_alpha()
        # Scale the image to fit the tile size
        self.image = pygame.transform.scale(self.image, (size // 2, size // 2))
        # Position the coin in the center of its tile space
        self.rect = self.image.get_rect(center = (pos[0] + size // 2, pos[1] + size // 2))

    def update(self, x_shift):
        # Move the coin with the world scroll
        self.rect.x += x_shift
