import pygame
from random import randint
pygame.init()

screen = pygame.display.set_mode((600, 600))

class Circle:
    def __init__(self, color, radius):
        self.x = 300
        self.y = 300
        self.color = color
        self.radius = radius

    def draw(self):
        pygame.draw.circle(self)


ball1 = Circle((randint(0, 255), randint(0, 255), randint(0, 255)), 40)
ball2 = Circle((randint(0, 255), randint(0, 255), randint(0, 255)), 60)
ball3 = Circle((randint(0, 255), randint(0, 255), randint(0, 255)), 80)
ball4 = Circle((randint(0, 255), randint(0, 255), randint(0, 255)), 100)

        
        