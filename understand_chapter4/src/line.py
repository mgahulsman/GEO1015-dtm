from dataclasses import dataclass

from understand_chapter4.src.point import Point


@dataclass
class Line:
    '''Linear line: y = ax + b'''
    a: float
    b: float

    def __eq__(self, other: object) -> bool:
        match other:
            case Line(a=self.a, b=self.b):
                return True
            case Line():
                return False
            case _:
                raise NotImplementedError
            
    def y(self, x):
        return self.a * x + self.b
            
    @staticmethod
    def find_intersection(line1: "Line", line2: "Line") -> Point | None:     
        is_parallel = line1.a == line2.a
        if is_parallel:
            return None

        x = (line2.b - line1.b) / (line1.a - line2.a) 
        y = line1.y(x)

        return Point(x, y)