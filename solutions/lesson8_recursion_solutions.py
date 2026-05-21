# Lesson 8 Solutions: Recursion

def print_n_to_1(n, lst=None):
    if lst is None:
        lst = []
    if n < 1:
        return lst
    lst.append(n)
    return print_n_to_1(n - 1, lst)


def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def count_digits(n):
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)


def power(base, exp):
    if exp == 0:
        return 1
    if exp == 1:
        return base
    half = power(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    else:
        return base * half * half


if __name__ == "__main__":
    # Test assertions
    print("Testing print_n_to_1...")
    assert print_n_to_1(5) == [5, 4, 3, 2, 1]
    assert print_n_to_1(1) == [1]
    print("print_n_to_1 passed!")

    print("\nTesting fibonacci...")
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(6) == 8
    print("fibonacci passed!")

    print("\nTesting count_digits...")
    assert count_digits(12345) == 5
    assert count_digits(7) == 1
    print("count_digits passed!")

    print("\nTesting power...")
    assert power(2, 8) == 256
    assert power(3, 5) == 243
    assert power(5, 0) == 1
    print("power passed!")
    
    print("\nAll tests passed successfully!")
