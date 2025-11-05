import pygame
from random import randint
pygame.init()

screen = pygame.display.set_mode((600, 600))
red = (255, 0, 0)
green = (0, 255, 0)
yellow = (255, 255, 0)
white = (255, 255, 255)
black = (0, 0, 0)

class Circle:
    def __init__(self, color, pos, radius, width = 0):
        self.pos = pos
        self.color = color
        self.width = width
        self.radius = radius
        self.screen = screen

    def draw(self):
        pygame.draw.circle(self.screen, self.color, self.pos, self.radius, self.width)

position = (300, 300)
radius = 50
width = 2
pygame.draw.circle(screen, red, position, radius, width)
pygame.display.update()

#yellow_circle = Circle(yellow, position, radius - 20, width)
        

        
