from __future__ import annotations
from typing import Union

##Vector 2D class
class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
## Vector Addition
    def __add__(self, other: 'Vector2D') -> 'Vector2D':
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y) 
## Vector Subtraction
    def __sub__(self, other: 'Vector2D') -> 'Vector2D':
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x, self.y - other.y)
## Scalar Multiplication
    def __mul__(self, scalar: float) -> 'Vector2D':
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self.x * scalar, self.y * scalar) 
## When printing a list of vectors it gives a better answer than memory address
    def __repr__(self) -> str:
        return f"Vector2D(x={self.x}, y={self.y})"
## When someone does print(v) instead of object location it gives an output like this (3.14, 2.72)
    def __str__(self) -> str:
        return f"({self.x:.2f}, {self.y:.2f})"
##Sample input to test the class
if __name__ == "__main__":
    v1 = Vector2D(1, 2)
    v2 = Vector2D(3, 4)

    print("v1:", v1)
    print("v2:", v2)
    print("v1 + v2 =", v1 + v2)
    print("v2 - v1 =", v2 - v1)
    print("v1 * 0.5 =", v1 * 0.5)  