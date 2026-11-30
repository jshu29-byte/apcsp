"""Describe your program here."""

from dataclasses import dataclass

import canvas
import pygame

app_size = (600, 600)


@dataclass
class State:
    pass


def setup():
    return State()

def oren(screen: pygame.Surface):
    canvas.circle(screen, "black", (0, 0), 50, 1)
    canvas.circle(screen, "black", (-16, -16), 10, 1)
    canvas.circle(screen, "black", (16, -16), 10, 1)
    canvas.line(screen, "black", (0, -16), (8, 16))
    canvas.line(screen, "black", (0, 16), (8, 16))
    canvas.ellipse(screen, "black", (-16, 22, 32, 16), 1)
    canvas.rect(screen, "white", (-16, 22, 32, 8))

def draw(screen: pygame.Surface, state: State):
    screen.fill("white")
