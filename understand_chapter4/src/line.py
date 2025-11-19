from dataclasses import dataclass
from typing import Iterable, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from understand_chapter4.src.point import Point


@dataclass
class Line:
    a: float
    b: float
    c: float

    @property
    def coefficient(self) -> float:
        '''Returns the coefficient (a) when the line would be in the vorm of: y = ax + b'''
        return -self.a / self.b

    def __eq__(self, other: object) -> bool:
        match other:
            case Line(a=self.a, b=self.b, c=self.c):
                return True
            case Line():
                return False
            case _:
                raise NotImplementedError
            
    @staticmethod
    def find_intersection(line1: "Line", line2: "Line") -> Union["Point", None]:   
        from understand_chapter4.src.point import Point
        determinant = line1.a * line2.b - line2.a * line1.b
        parrellel = determinant == 0 
        if parrellel:
            return None
        
        # ax + by = c
        # ax = c - by
        # x = (c - by) / a
        # (c - by) / a = (f - ey) / d
        # (c - by) = (f - ey) / d * 


        # y = (c - ax) / b


        determinant_x = line1.c * line2.b - line2.c * line1.b
        determinant_y = line1.a * line2.c - line2.a * line1.c

        x = determinant_x / determinant
        y = determinant_y / determinant

        return Point(x, y)
    
Line.find_intersection(Line(1,1,1), Line(-1,-1,-1))