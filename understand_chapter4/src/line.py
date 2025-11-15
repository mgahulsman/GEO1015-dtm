from dataclasses import dataclass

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
    def find_intersection(line1: "Line", line2: "Line") -> Point | None:     
        determinant = line1.A * line2.B - line2.A * line1.B
        parrellel = determinant == 0 
        if parrellel:
            return None

        determinant_x = line1.C * line2.B - line2.C * line1.B
        determinant_y = line1.A * line2.C - line2.A * line1.C

        x = determinant_x / determinant
        y = determinant_y / determinant

        return Point(x, y)