import pygame
from pygame.locals import *
import sys


BLACK = (0, 0, 0)
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
FPS = 30
# 1 - Import packages
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()

# 2 - Define constants
dog = pygame.image.load("Lab6/dog.png").convert_alpha()
dog = pygame.transform.scale(dog, (100, 100))

# 3 - Initialize the world
dog_rect = dog.get_rect()

# 4 - Load assets: image(s), sounds, etc.
dog_rect.left = 0
dog_rect.top = 360

# 5 - Initialize variables
speed = 5
# 6 - Loop forever
while True:

    # 7 - Check for and handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

     # 8 - Do any "per frame" actions
    dog_rect.x += speed

    
    if dog_rect.left <= 0:
        speed = abs(speed)     # move right
    elif dog_rect.right >= WINDOW_WIDTH:
        speed = -abs(speed)    # move left

    # 9 - Clear the window before drawing it again
    window.fill(BLACK)
    # 10 - Draw the window elements
    window.blit(dog, dog_rect)
    # 11 - Update the window
    pygame.display.update()
    # 12 - Slow things down a bit
    clock.tick(FPS)