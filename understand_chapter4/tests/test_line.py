from understand_chapter4.src.line import Line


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
