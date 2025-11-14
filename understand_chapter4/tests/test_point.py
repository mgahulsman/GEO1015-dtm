import math
import pytest
from understand_chapter4.src.point import Point
from understand_chapter4.src.vector import Vector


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

def test_midpoint_simple_average():
    p1 = Point(1.0, 1.0)
    p2 = Point(5.0, 7.0)
    expected = Point(3.0, 4.0)
    assert p1._midpoint(p2) == expected

def test_midpoint_with_negative_coordinates():
    p1 = Point(-10.0, 5.0)
    p2 = Point(2.0, -1.0)
    expected = Point(-4.0, 2.0)
    assert p1._midpoint(p2) == expected

def test_midpoint_is_correct_for_same_point():
    p1 = Point(3.5, -2.5)
    p2 = Point(3.5, -2.5)
    expected = Point(3.5, -2.5)
    assert p1._midpoint(p2) == expected

def test_normal_vector_horizontal_line():
    p1 = Point(1.0, 1.0)
    p2 = Point(5.0, 1.0)
    expected = Vector(4.0, 0.0)
    assert p1._normal_vector(p2) == expected

def test_normal_vector_diagonal_line():
    p1 = Point(1.0, 1.0)
    p2 = Point(3.0, 3.0)
    expected = Vector(2.0, 2.0)
    assert p1._normal_vector(p2) == expected

def test_normal_vector_reverse_direction():
    p1 = Point(3.0, 3.0)
    p2 = Point(1.0, 1.0)
    expected = Vector(-2.0, -2.0)
    assert p1._normal_vector(p2) == expected

def test_find_coefficient():  
    p1 = Point(0.0, 0.0)
    p2 = Point(4.0, 2.0)
    n_vec = p1._normal_vector(p2)
    correct_C = 10.0 
    
    assert math.isclose(p1._find_coefficient(p2, n_vec), correct_C)

def test_bisector_simple_diagonal():
    p1 = Point(1.0, 1.0)
    p2 = Point(3.0, 3.0)
    expected_A, expected_B, expected_C = 2.0, 2.0, 8.0
    
    A, B, C = p1.perpendicular_bisector(p2)
    
    assert math.isclose(A, expected_A)
    assert math.isclose(B, expected_B)
    assert math.isclose(C, expected_C)
    print("Test 1 Passed: Simple diagonal bisector.")

def test_bisector_horizontal_line():
    p1 = Point(1.0, 5.0)
    p2 = Point(5.0, 5.0)
    
    expected_A, expected_B, expected_C = 4.0, 0.0, 12.0
    
    A, B, C = p1.perpendicular_bisector(p2)
    
    assert math.isclose(A, expected_A)
    assert math.isclose(B, expected_B)
    assert math.isclose(C, expected_C)