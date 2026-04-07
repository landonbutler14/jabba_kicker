
# 1 - Import packages
import pygame
from pygame.locals import *
import sys

# 2 - Define constants
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
FRAMES_PER_SECOND = 30 
       
# 3 - Initialize the world
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()

# 4 - Load assets: image(s), sounds, etc.
dog = pygame.image.load("Lab6/dog.png").convert_alpha()
dog = pygame.transform.scale(dog, (100, 100))

# 5 - Initialize variables
x = 0
y = 320
speed = 5
dog_rect = dog.get_rect()
# 6 - Loop forever
while True:
    
    # 7 - Check for and handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            

    # 8 - Do any "per frame" actions
    x += speed
    if x <= 0:
        speed = abs(speed)
    
    elif x + dog.get_width() >= WINDOW_WIDTH:
        speed = -abs(speed) 

   # 9 - Clear the window before drawing it again
    window.fill(BLACK)
    
    # 10 - Draw the window elements
    window.blit(dog, (x, y))

    # 11 - Update the window
    pygame.display.update()

    # 12 - Slow things down a bit
    clock.tick(FRAMES_PER_SECOND)  # make pygame wait 
    