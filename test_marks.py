from marks.py import calculate

def test_pass():
    assert calculate([80, 70, 60, 90, 50]) == (350, 70.0, "Pass")

def test_fail():
    assert calculate([80, 70, 30, 90, 50]) == (320, 64.0, "Fail")