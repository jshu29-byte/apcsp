from dataclasses import dataclass
import pygame
import canvas

app_size = (600,600)

@dataclass
class State:
    radius: float = 50
    x: float = 250
    gb: int = 255
    clicks: int = 0
    mouth_open: bool = False

STEP = 5

def setup():
    return State

def inside_circle(x: float, y: float, cx: float, cy: float, radius: float) -> bool:
     dx = x - cx
     dy = y - cy
     return dx * dx + dy * dy < radius * radius

def on_mouse_down(state: State, pos, button):
    x, y = pos
    if state.clicks < 10:
        state.gb = state.gb - 10
        state.clicks = state.clicks + 1
        if inside_circle(x, y, 300, 300, state.radius):
            state.radius = state.radius + STEP
        else:
            state.radius = state.radius - STEP

def on_mouse_move(state: State, pos):
    x, y = pos
    if inside_circle(x, y, 300, 300, state.radius):
        state.mouth_open = True
    else:
        state.mouth_open = False


def draw(screen: pygame.Surface, state: State):
    screen.fill("white")
    pygame.draw.circle(screen, "black", (300, 300), state.radius, 3)
    pygame.draw.line(screen, "black", (300 + state.radius, 250), (300 + state.radius, state.x), 3)
    cheeks_x = 0.5 * state.radius
    cheeks_y = 0.2 * state.radius
    pygame.draw.circle(screen,"black", (300 + cheeks_x, 280 + cheeks_y), 0.1 * state.radius)
    pygame.draw.circle(screen,"black", (300 - cheeks_x, 280 + cheeks_y), 0.1 * state.radius)
    pygame.draw.circle(screen, (255,state.gb,state.gb), (300 + cheeks_x, 300 + cheeks_y), 0.3 * state.radius)
    pygame.draw.circle(screen, (255,state.gb,state.gb), (300 - cheeks_x, 300 + cheeks_y), 0.3 * state.radius)
    pygame.draw.line(screen, "black", (300, 300 - cheeks_y), (300 + 0.1*state.radius, 300 + cheeks_y), 3)
    pygame.draw.line(screen, "black", (300 + 0.1*state.radius, 300 + cheeks_y), (300 - 0.1*state.radius, 300 + cheeks_y), 3)
    if state.clicks >= 10:
        pygame.draw.line(screen, "black", (0, 0), (600, 600), 30)
        pygame.draw.line(screen, "black", (600, 0), (0, 600), 30)
    if state.mouth_open:
        pygame.draw.circle(screen, "black", (300, 300 + 0.35 * state.radius), 0.25 * state.radius)
    else:
         pygame.draw.line(screen, "black", (300 - 0.25 * state.radius, 300 + 0.35 * state.radius),(300 + 0.25 * state.radius, 300 + 0.35 * state.radius),3)

SPEED = 20

def on_tick(state: State, dt: float):
    state.x = state.x - SPEED * dt
