from dataclasses import dataclass

import pygame

@dataclass(frozen=True)
class Transform:
    x: float = 0
    y: float = 0
    scale: float = 1

_stack = []

def push_transform(x=0, y=0, scale=1):
    _stack.append(Transform(x, y, scale))

def pop_transform():
    if len(_stack) == 0:
        raise RuntimeError
    _stack.pop()


def with_transform(x, y, scale, draw_fn, data=None):
     push_transform(x, y, scale)
     if data is None:
         draw_fn()
     else:
         draw_fn(data)
     pop_transform()

def finish_frame():
    if len(_stack) == 0:
        return None
    count = len(_stack)
    _stack.clear()
    if count == 1:
        times = "time"
    else:
        times = "times"


