def greet(name):
    return f"Hello, {name}! Welcome to ECE_3118 Software Lab."


def add_numbers(a, b):
    return a + b


if __name__ == "__main__":
    print(greet("Amit"))
    result = add_numbers(5, 3)
    print(f"5 + 3 = {result}")
