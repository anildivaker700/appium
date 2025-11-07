import pytest

@pytest.fixture()
def test_login():
    print("First Login test")
    yield
    print("this will execute in the last") #because of yield this line execute in the last

def test_home_screen(test_login):
    print("Home screen test later")

def test_header(test_login):
    print("Test header after login")