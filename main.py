from calculator import add, subtract, multiply, divide

def greet(name):
    return f"Hello, {name}! Welcome to Git Practice."

def main():
    print(greet("Learner"))
    print("10 + 5 =", add(10, 5))
    print("10 - 5 =", subtract(10, 5))
    print("10 * 5 =", multiply(10, 5))
    print("10 / 5 =", divide(10, 5))

if __name__ == "__main__":
    main()