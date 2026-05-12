from main import greet

def test_greet():
    assert greet("Alice") == "Hello, Alice! Welcome to Git Practice."
    assert greet("Bob") == "Hello, Bob! Welcome to Git Practice."