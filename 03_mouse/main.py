import pygame


def draw(screen: pygame.Surface, state):
    screen.fill("white")


    x, y = pygame.mouse.get_pos()


    pygame.draw.circle(screen, "black", (x, y), 30, 2)
    pygame.draw.line(screen, "black", (x - 30, y), (x + 30, y), 2)
    pygame.draw.line(screen, "black", (x, y - 30), (x, y + 30), 2)
