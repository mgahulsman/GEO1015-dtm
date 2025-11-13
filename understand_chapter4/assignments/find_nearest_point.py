from collections.abc import Iterable
import math

from understand_chapter4.point import Point


def find_nearest_point(p: Point, points: Iterable[Point]) -> Point:
    return min(points, key=lambda q: math.sqrt((p.x - q.x) ** 2 + (p.y - q.y) ** 2))



points = [Point(2, 8), Point(5, 1), Point(9, 7)]
point = Point(6,5)
print(find_nearest_point(point, points))