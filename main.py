import pygame
mw = pygame.display.set_mode(
    (500, 500)
)
LIGHT_BLUE = (200, 200, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
clock = pygame.time.Clock()
mw.fill(LIGHT_BLUE)

class Area():
    def __init__(self, x, y, widht, height, color):
        self.rect = pygame.Rect(x, y, widht, height)
        self.color = color
    def color(self, new_color):
        self.color = new_color
    def fill(self):
        pygame.draw.rect(mw, self.color, self.rect,)
    def outline(self, frame_color, thickness):
        pygame.draw.rect(mw, frame_color, self.rect, thickness)
card = Area(10, 10, 100, 100, RED)
while True:
    event = pygame.event.wait()
    if event.type == pygame.QUIT:
        break
    card.fill()
    card.outline(GREEN, 10)
    pygame.display.update()
    clock.tick(40)