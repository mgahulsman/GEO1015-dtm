from understand_chapter4.assignments.find_nearest_point import find_nearest_point
from understand_chapter4.point import Point


def test_find_nearest_point():
    points = [Point(2, 8), Point(5, 1), Point(9, 7)]
    point = Point(6,5)
    true_nearest_point = Point(9,7)
    result = find_nearest_point(point, points)
    assert result == true_nearest_point