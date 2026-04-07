# pygame demo 0 - window only

# 1 - Import packages
import pygame
from pygame.locals import *
import sys
import random

# 2 - Define constants
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
FRAMES_PER_SECOND = 30
# BALL_WIDTH_HEIGHT = 100
# MAX_WIDTH = WINDOW_WIDTH - BALL_WIDTH_HEIGHT
# MAX_HEIGHT =  WINDOW_HEIGHT - BALL_WIDTH_HEIGHT
N_PIXLES_TO_MOVE = 10
# 3 - Initialize the world
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()
xSpeed = N_PIXLES_TO_MOVE
ySpeed = N_PIXLES_TO_MOVE

# 4 - Load assets: image(s), sound(s),  etc.
ballImage = pygame.image.load("games/images/ball.png")

# 5 - Initialize variables
ballX = random.randrange(MAX_WIDTH)
ballY = random.randrange(MAX_HEIGHT)
ballRect = pygame.Rect(ballX, ballY, BALL_WIDTH_HEIGHT, BALL_WIDTH_HEIGHT)

# 6 - Loop forever
while True:

# 7 - Check for and handle events
    for event in pygame.event.get():
        # Clicked the close button? Quit pygame and end program 
        if event.type == pygame.QUIT:           
            pygame.quit()  
            sys.exit()
        # if event.type == pygame.MOUSEBUTTONUP:
        #     if ballRect.collidepoint(event.pos):
        #         ballX = random.randrange(MAX_WIDTH)
        #         ballY = random.randrange(MAX_HEIGHT)
        #         ballRect = pygame.Rect(ballX, ballY, BALL_WIDTH_HEIGHT, BALL_WIDTH_HEIGHT)
        #         print("Hit")
        # if event.type == pygame.KEYDOWN:
        #     if event.key == pygame.K_LEFT:
        #         ballX = ballX - N_PIXLES_TO_MOVE
        #     elif event.key == pygame.K_RIGHT:
        #         ballX += N_PIXLES_TO_MOVE
        #     elif event.key == pygame.K_DOWN:
        #         ballY += N_PIXLES_TO_MOVE
        #     elif event.key == pygame.K_UP:
        #         ballY = ballY - N_PIXLES_TO_MOVE
        #     ballRect = pygame.Rect(ballX, ballY, BALL_WIDTH_HEIGHT, BALL_WIDTH_HEIGHT)
            
    


    # 8 - Do any "per frame" actions
    #    keyPressedTuple = pygame.key.get_pressed() 
    #     ballRect = pygame.Rect(ballX, ballY, BALL_WIDTH_HEIGHT, BALL_WIDTH_HEIGHT)
    ballX += xSpeed
    ballY += ySpeed
    if (ballX < 0) or (ballX >= MAX_WIDTH):
        xSpeed = -xSpeed
    if (ballY < 0) or (ballY >=MAX_HEIGHT):
        ySpeed = -ySpeed
    # 9 - Clear the window
    window.fill(BLACK)
    
    # 10 - Draw all window elements
    window.blit(ballImage, (ballX, ballY))
    # 11 - Update the window
    pygame.display.update()

    # 12 - Slow things down a bit
    clock.tick(FRAMES_PER_SECOND)  # make pygame wait