import pygame
import canvas

def setup():
    return State

pygame.init()

class State:
    x: float = 320

def smiling(x=0, distance=5):
    return x + distance

def katie(screen: pygame.Surface, state: State):
    canvas.circle(screen, "black", (state.x,250), 50, 1)
    
def draw(screen, State):
    screen.fill("white")
    katie(screen, State)

def on_mouse_down(state: State, pos, button):
    click_x, click_y = pos
    if click_x > state.x:
        state.x = state.x + 10
    else:
        state.x = state.x - 10