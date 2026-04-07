import pygame
from pygame.locals import *
import random

class Ball():
    def __init__(self, window, windowWidth, windowHeight)->None:
        self.window = window
        self.windowWidth = windowWidth
        self.windowHeight = windowHeight

        self.image = pygame.image.load("games/images/ball.png")
        ballRect = self.image.get_rect()
        self.width = ballRect.width
        self.height = ballRect.height
        self.maxWidth = windowWidth - self.width
        self.maxHeight = windowHeight -self.height

        self.x = random.randrange(self.maxWidth)
        self.y = random.randrange(self.maxHeight)

        speedList = [-4,-3,-2,-1,1,2,3,4]
        self.xSpeed = random.choice(speedList)
        self.ySpeed = random.choice(speedList)
    def draw(self)->None:
        self.window.blit(self.image, (self.x, self.y))
    def update(self) -> None:
        self.x += self.xSpeed
        self.y += self.ySpeed

        # Right wall
        if self.x >= self.maxWidth:
            self.xSpeed = -self.xSpeed

        # Left wall
        if self.x <= 0:
            self.xSpeed = -self.xSpeed

        # Bottom wall
        if self.y >= self.maxHeight:
            self.ySpeed = -self.ySpeed

        # Top wall
        if self.y <= 0:
            self.ySpeed = -self.ySpeed

    


            


    




    