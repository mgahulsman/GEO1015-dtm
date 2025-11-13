from dataclasses import dataclass
import math
from typing import Iterable

from understand_chapter4.errors import SamePointError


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
            
    def dist_to_other(self, other: "Point") -> float:
        if self == other:
            raise SamePointError
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    def find_nearest_point(self, points: Iterable["Point"]) -> "Point":
        return min(points, key=lambda other: self.dist_to_other(other))
