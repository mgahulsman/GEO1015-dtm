import pytest
from understand_chapter4.src.point import Point


def test_points_are_equal_if_coordinates_match():
    p1 = Point(x=10.0, y=5.0)
    p2 = Point(x=10.0, y=5.0)
    assert p1 == p2

def test_points_are_not_equal_if_coordinates_differ():
    p1 = Point(x=1.0, y=2.0)
    p2 = Point(x=1.1, y=2.0)
    assert p1 != p2

def test_squared_dist_to_other_calculates_correct_value():
    p_origin = Point(0, 0)
    p_far = Point(3, 4)
    assert p_origin.squared_dist_to_other(p_far) == 25.0

def test_squared_dist_to_other_is_zero_for_same_point():
    p1 = Point(1, 1)
    p2 = Point(1, 1)
    assert p1.squared_dist_to_other(p2) == 0.0

def test_find_nearest_point_returns_closest():
    target = Point(6, 5)
    candidates = [Point(2, 8), Point(5, 1), Point(9, 7)]
    expected = Point(9, 7) 
    assert target.find_nearest_point(candidates) == expected

def test_find_nearest_point_handles_ties_correctly():
    target = Point(2, 0)
    candidates = [Point(1, 0), Point(3, 0)]
    assert target.find_nearest_point(candidates) == Point(1, 0)

def test_find_nearest_point_on_empty_list_raises_valueerror():
    target = Point(0, 0)
    with pytest.raises(ValueError):
        target.find_nearest_point([])