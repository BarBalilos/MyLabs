def greet(name):
    return f"Hello, {name}!"

def add(x, y):
    return x+y

def max_of_three(a, b, c):
    return max(a, b, c)

def area_of_rectangle(length, width):
    return length * width
if __name__ == "__main__":
    # This code only runs when helper.py is executed directly (not when imported)
    print("This is the helper module containing utility functions.")
    print("Import these functions in main.py to use them!")
    
    # You can also add test calls here to verify your functions work correctly