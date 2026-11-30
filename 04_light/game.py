
import pygame

click_x = 0
click_y = 0


def on_mouse_down(state, pos, button):
    global click_x, click_y
    click_x, click_y = pos


def light(screen):
    
    pygame.draw_rect((0, 0, 0), (0, 0, 50, 100))
    pygame.draw_circle(screen, (255, 0, 0), (0, 20, 20))
    pygame.draw_circle(screen, (255, 0, 0), (0, 50, 20))
    pygame.draw_circle(screen, (255, 0, 0), (0, 80, 20))


def draw(screen):
    canvas.push_transform()
    canvas.translate(click_x, click_y)
    light(screen)
    canvas.pop_transform()
