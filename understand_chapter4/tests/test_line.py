import math
from understand_chapter4.src.line import Line
from understand_chapter4.src.point import Point


def test_line_instantiation_and_access():
    l = Line(a=2.0, b=2.0, c=8.0)
    assert l.a == 2.0
    assert l.b == 2.0
    assert l.c == 8.0

def test_lines_with_equal_coefficients_are_equal():
    l1 = Line(a=1.5, b=-3.0, c=5.0)
    l2 = Line(a=1.5, b=-3.0, c=5.0)
    assert l1 == l2

def test_lines_with_different_coefficients_are_not_equal():
    l1 = Line(a=4.0, b=0.0, c=12.0)
    l2 = Line(a=4.0, b=1.0, c=12.0)
    
    assert l1 != l2

def test_find_intersection_general_case():
    line1 = Line(a=1.0, b=1.0, c=3.0)
    line2 = Line(a=1.0, b=-1.0, c=1.0)
    expected_point = Point(2.0, 1.0)
    result = Line.find_intersection(line1, line2)
    
    assert result == expected_point

def test_find_intersection_parallel_lines():
    line1 = Line(a=2.0, b=4.0, c=8.0)
    line2 = Line(a=4.0, b=8.0, c=10.0)
    result = Line.find_intersection(line1, line2)
    
    assert result is None


def test_voronoi_vertex_calculation():
    p1 = Point(0.0, 0.0)
    p2 = Point(6.0, 0.0)
    p3 = Point(0.0, 4.0)
    line12 = p1.perpendicular_bisector(p2) 
    line13 = p1.perpendicular_bisector(p3)
    result = Line.find_intersection(line12, line13)
    expected_point = Point(3, 2)
    
    assert result == expected_point

def test_find_intersection_general_case():
    line1 = Line(a=1.0, b=1.0, c=3.0)
    line2 = Line(a=1.0, b=-1.0, c=1.0)
    expected = Point(2.0, 1.0)
    result = Line.find_intersection(line1, line2)
    
    assert result == expected

def test_find_intersection_parallel_lines():
    line1 = Line(a=2.0, b=4.0, c=8.0) 
    line2 = Line(a=4.0, b=8.0, c=10.0) 
    result = Line.find_intersection(line1, line2)
    
    assert result is None


def test_voronoi_vertex_calculation():
    p1 = Point(0.0, 0.0)
    p2 = Point(6.0, 0.0)
    p3 = Point(0.0, 4.0)
    line12 = p1.perpendicular_bisector(p2) 
    line13 = p1.perpendicular_bisector(p3)
    
    result = Line.find_intersection(line12, line13)
    expected_x, expected_y = 3.0, 2.0
    
    assert math.isclose(result.x, expected_x)
    assert math.isclose(result.y, expected_y)