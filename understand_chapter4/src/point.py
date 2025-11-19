from dataclasses import dataclass
from typing import Iterable

from understand_chapter4.src.line import Line
from understand_chapter4.src.vector import Vector


@dataclass
class Point:
    x: float
    y: float

    def __eq__(self, other: object) -> bool:
        match other:
            case Point(x=self.x, y=self.y):
                return True
            case Point():
                return False
            case _:
                raise NotImplementedError
            
    def __sub__(self, other: object) -> "Point":
        match other:
            case Point():
                dx = self.x - other.x
                dy = self.y - other.y
                return Point(dx, dy)
            case _:
                raise NotImplementedError

    def squared_dist_to_other(self, other: "Point") -> float:
        diff = self - other
        return diff.x * diff.x + diff.y * diff.y

    def find_nearest_point(self, points: Iterable["Point"]) -> "Point":
        return min(points, key=lambda other: self.squared_dist_to_other(other))
    
    def _normal_vector(self, other: "Point") -> "Vector":
        n_vec = other - self
        return Vector(n_vec.x, n_vec.y)
    
    def _midpoint(self, other: "Point") -> "Point":
        x = (self.x + other.x) / 2
        y = (self.y + other.y) / 2
        return Point(x, y)
    
    def _find_coefficient(self, other: "Point", n_vec: "Vector") -> float:
        m_point = self._midpoint(other)
        return n_vec.x * m_point.x + n_vec.y * m_point.y
    
    def perpendicular_bisector(self, other: "Point") -> Line:
        n_vec = self._normal_vector(other)
        coef = self._find_coefficient(other, n_vec)
        vertical = n_vec.y == 0
        
        # TODO: check code in debug mode and see if this is needed.
        if vertical:
            return Line(1, 0, self.x)

        a = -n_vec.x / n_vec.y
        b = 1
        c = coef / n_vec.y

        return Line(a, b, c)
