import pygame
#from random import randint
pygame.init()

screen = pygame.display.set_mode((600, 600))
red = (255, 0, 0)
green = (0, 255, 0)
yellow = (255, 255, 0)
white = (255, 255, 255)
black = (0, 0, 0)
screen.fill(white)

class Circle:
    def __init__(self, color, pos, radius, width = 0):
        self.pos = pos
        self.color = color
        self.width = width
        self.radius = radius
        self.screen = screen

    def draw(self):
        pygame.draw.circle(self.screen, self.color, self.pos, self.radius, self.width)

    def grow(self, x):
        self.radius += x
        pygame.draw.circle(self.screen, self.color, self.pos, self.radius, self.width)

circle = Circle(yellow, (300, 300), 30, 0)
circle2 = Circle(green, (300, 300), 50, 20)
circle3 = Circle(red, (300, 300), 70, 20)

while True:
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            circle.draw()
            circle2.draw()
            circle3.draw()
            pygame.display.update()
            
        elif event.type == pygame.MOUSEBUTTONUP:
            circle.grow(2)
            circle2.grow(2)
            circle3.grow(2)
            pygame.display.update()
            
