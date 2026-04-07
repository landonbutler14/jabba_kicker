# pygame demo 4(c), one image, bounce around the window - with sound

# 1 - Import packages
import pygame
from pygame.locals import *
import sys
import random
from ball import *
from button import SimpleButton
# 2 - Define constants
BLACK = (0, 0, 0)
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
FRAMES_PER_SECOND = 45
N_PIXELS_PER_FRAME = 3
N_BALLS = 5
# 3 - Initialize the world
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()

# 4 - Load assets: image(s), sound(s),  etc.
ballImage = pygame.image.load('games/images/ball.png')
bounceSound = pygame.mixer.Sound('games/sounds/boing.wav')
pygame.mixer.music.load('games/sounds/background.mp3')
pygame.mixer.music.play(-1, 0.0)


# 5 - Initialize variables
    #aball = Ball(window, WINDOW_WIDTH, WINDOW_HEIGHT)
ballList = []
for oBall in range(N_BALLS):
    oBall = Ball(window,WINDOW_WIDTH,WINDOW_HEIGHT)
    ballList.append(oBall)
button1 = SimpleButton(window,(260,360),"games/images/buttonUp.png","games/images/buttonDown.png")
"""
ballRect = ballImage.get_rect()
MAX_WIDTH = WINDOW_WIDTH - ballRect.width
MAX_HEIGHT = WINDOW_HEIGHT - ballRect.height
ballRect.left = random.randrange(MAX_WIDTH)
ballRect.top = random.randrange(MAX_HEIGHT)
xSpeed = N_PIXELS_PER_FRAME
ySpeed = N_PIXELS_PER_FRAME
"""
# 6 - Loop forever
while True:

    # 7 - Check for and handle events
    for event in pygame.event.get():
        # Clicked the close button? Quit pygame and end the program  
        if event.type == pygame.QUIT:
            # if it is quit the game
            pygame.quit()
            sys.exit()
        if button1.handleEvent(event):
             print("CLICKED")
    
         
    

    # 8 - Do any "per frame" actions
    for oBall in ballList:
            oBall.update()


            # if (ballRect.left < 0) or (ballRect.right >= WINDOW_WIDTH):
            #     xSpeed = -xSpeed  # reverse X direction
            #     bounceSound.play()

            # if (ballRect.top < 0) or (ballRect.bottom >= WINDOW_HEIGHT):
            #     ySpeed = -ySpeed  # reverse Y direction
            #     bounceSound.play()

            # Update the rectangle of the ball, based on the speed in two directions
            # ballRect.left = ballRect.left + xSpeed
            # ballRect.top = ballRect.top + ySpeed

    # 9 - Clear the window before drawing it again
    window.fill(BLACK)
    
    # 10 - Draw the window elements
    for oBall in ballList:
        oBall.draw()
    button1.draw()

    # 11 - Update the window
    pygame.display.update()
    
    # 12 - Slow things down a bit
    clock.tick(FRAMES_PER_SECOND)  # make pygame wait