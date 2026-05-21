# Lesson 6: Searching Practice Problems

def linear_search(arr, target):
    """
    Scans the array and returns the index of 'target'.
    If not found, return -1.
    
    Time Complexity: O(N)
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


def binary_search_iterative(arr, target):
    """
    Searches a sorted array 'arr' for 'target' using an iterative approach.
    Returns the index, or -1 if not found.
    
    Time Complexity: O(log N)
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


def binary_search_recursive(arr, target, low, high):
    """
    Searches a sorted array 'arr' for 'target' using recursion.
    Returns the index, or -1 if not found.
    
    Time Complexity: O(log N)
    Space Complexity: O(log N) due to system call stack
    """
    # TODO: Implement your solution here
    pass


def exponential_search(arr, target):
    """
    Searches a sorted array 'arr' for 'target' using Exponential Search.
    Returns the index, or -1 if not found.
    
    Time Complexity: O(log i) where i is the index of the target
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


if __name__ == "__main__":
    # Test cases to verify your solutions
    sorted_arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

    # 1. Linear Search
    print("Testing linear_search...")
    assert linear_search(sorted_arr, 23) == 5
    assert linear_search(sorted_arr, 100) == -1
    print("linear_search passed!")

    # 2. Iterative Binary Search
    print("\nTesting binary_search_iterative...")
    assert binary_search_iterative(sorted_arr, 23) == 5
    assert binary_search_iterative(sorted_arr, 12) == 3
    assert binary_search_iterative(sorted_arr, 99) == -1
    print("binary_search_iterative passed!")

    # 3. Recursive Binary Search
    print("\nTesting binary_search_recursive...")
    assert binary_search_recursive(sorted_arr, 23, 0, len(sorted_arr) - 1) == 5
    assert binary_search_recursive(sorted_arr, 72, 0, len(sorted_arr) - 1) == 8
    assert binary_search_recursive(sorted_arr, 10, 0, len(sorted_arr) - 1) == -1
    print("binary_search_recursive passed!")

    # 4. Exponential Search
    print("\nTesting exponential_search...")
    assert exponential_search(sorted_arr, 23) == 5
    assert exponential_search(sorted_arr, 2) == 0
    assert exponential_search(sorted_arr, 91) == 9
    assert exponential_search(sorted_arr, 15) == -1
    print("exponential_search passed!")
    
    print("\nAll tests passed successfully!")
