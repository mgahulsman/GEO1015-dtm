import math
from understand_chapter4.errors import SamePointError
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

def test_dist_to_other_calculates_pythagorean_distance():
    p_origin = Point(0, 0)
    p_far = Point(3, 4)
    assert math.isclose(p_origin.dist_to_other(p_far), 5.0)

def test_dist_to_other_raises_error_for_same_point():
    p1 = Point(1, 1)
    p2 = Point(1, 1)
    with pytest.raises(SamePointError):
        p1.dist_to_other(p2)

def test_find_nearest_point_returns_closest():
    # Arrange: (6, 5) is het dichtst bij (9, 7) - afstand van sqrt(13)
    target = Point(6, 5)
    candidates = [Point(2, 8), Point(5, 1), Point(9, 7)]
    expected = Point(9, 7) # De dichtstbijzijnde
    # Assert
    assert target.find_nearest_point(candidates) == expected

def test_find_nearest_point_handles_ties_correctly():
    # Arrange: Beide punten (1,0) en (3,0) liggen even ver van (2,0)
    target = Point(2, 0)
    candidates = [Point(1, 0), Point(3, 0)]
    # Assert: min() retourneert de EERSTE die de minimale key-waarde geeft
    # In dit geval moet het Point(1, 0) zijn
    assert target.find_nearest_point(candidates) == Point(1, 0)

def test_find_nearest_point_on_empty_list_raises_valueerror():
    # Arrange
    target = Point(0, 0)
    # Assert: min() op een lege iterable geeft een ValueError
    with pytest.raises(ValueError):
        target.find_nearest_point([])

def test_find_nearest_point_raises_error_if_self_is_in_list():
    # Arrange
    p = Point(5, 5)
    candidates = [Point(1, 1), p, Point(10, 10)] 
    # Assert: De methode roept dist_to_other(p) aan, wat SamePointError genereert.
    with pytest.raises(SamePointError):
        p.find_nearest_point(candidates)