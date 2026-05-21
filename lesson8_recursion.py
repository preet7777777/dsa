# Lesson 8: Recursion Practice Problems

def print_n_to_1(n, lst=None):
    """
    Appends numbers from n down to 1 recursively to 'lst'.
    Returns the list.
    
    Time Complexity: O(N)
    Space Complexity: O(N) due to recursion stack
    """
    if lst is None:
        lst = []
    # TODO: Implement your solution here
    return lst


def fibonacci(n):
    """
    Returns the n-th Fibonacci number.
    fib(0) = 0, fib(1) = 1, fib(2) = 1...
    Note: Standard recursion is O(2^N). Let's implement that first.
    
    Time Complexity: O(2^N)
    Space Complexity: O(N) due to stack depth
    """
    # TODO: Implement your solution here
    pass


def count_digits(n):
    """
    Returns the count of digits in a positive integer 'n'.
    Example: 1234 -> 4
    
    Time Complexity: O(log_10 N)
    Space Complexity: O(log_10 N)
    """
    # TODO: Implement your solution here
    pass


def power(base, exp):
    """
    Computes base^exp recursively.
    Optimize it to run in O(log exp) time instead of O(exp) by using:
      base^exp = (base^(exp/2))^2 if exp is even
      base^exp = base * (base^((exp-1)/2))^2 if exp is odd
    
    Time Complexity: O(log exp)
    Space Complexity: O(log exp)
    """
    # TODO: Implement your solution here
    pass


if __name__ == "__main__":
    # Test cases to verify your solutions
    
    # 1. Print N to 1
    print("Testing print_n_to_1...")
    assert print_n_to_1(5) == [5, 4, 3, 2, 1]
    assert print_n_to_1(1) == [1]
    print("print_n_to_1 passed!")

    # 2. Fibonacci
    print("\nTesting fibonacci...")
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(6) == 8
    print("fibonacci passed!")

    # 3. Count Digits
    print("\nTesting count_digits...")
    assert count_digits(12345) == 5
    assert count_digits(7) == 1
    print("count_digits passed!")

    # 4. Power Function
    print("\nTesting power...")
    assert power(2, 8) == 256
    assert power(3, 5) == 243
    assert power(5, 0) == 1
    print("power passed!")
    
    print("\nAll tests passed successfully!")
