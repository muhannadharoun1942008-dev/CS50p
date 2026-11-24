from bank import value

def test_0():
    assert value("hello") == 0

def test_20():
    assert value("hey") == 20

def test_100():
    assert value("what's up") == 100

def test_case():
    assert value("Hello") == 0

def test_phrase():
    assert value("hello, what's up") == 0

