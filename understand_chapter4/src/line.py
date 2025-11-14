from dataclasses import dataclass


@dataclass
class Line:
    a: float
    b: float
    c: float

    def __eq__(self, other: object) -> bool:
        match other:
            case Line(a=self.a, b=self.b, c=self.c):
                return True
            case Line():
                return False
            case _:
                raise NotImplementedError