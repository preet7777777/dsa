# Lesson 2: Arrays & Lists Practice Problems
# Complete each function without using Python built-in helpers like max(), count(), reverse(), or set().

def find_largest(nums):
    """
    Finds and returns the largest number in the list.
    If the list is empty, return None.
    
    Time Complexity: O(N)
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


def count_occurrences(nums, target):
    """
    Counts how many times 'target' appears in the list.
    
    Time Complexity: O(N)
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


def remove_duplicates(nums):
    """
    Removes duplicate elements from the list while preserving the original order.
    Returns a new list.
    
    Time Complexity: O(N)
    Space Complexity: O(N)
    """
    # TODO: Implement your solution here
    pass


def reverse_list_inplace(nums):
    """
    Reverses the elements of the list in-place (mutating the input list).
    Do not return a new list; modify 'nums' directly.
    
    Time Complexity: O(N)
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


if __name__ == "__main__":
    # Test cases to verify your solutions
    
    # 1. Find Largest
    print("Testing find_largest...")
    assert find_largest([1, 5, 3, 9, 2]) == 9
    assert find_largest([-10, -5, -3, -21]) == -3
    assert find_largest([]) is None
    print("find_largest passed!")

    # 2. Count Occurrences
    print("\nTesting count_occurrences...")
    assert count_occurrences([1, 2, 3, 2, 2, 4], 2) == 3
    assert count_occurrences([1, 2, 3], 5) == 0
    assert count_occurrences([], 1) == 0
    print("count_occurrences passed!")

    # 3. Remove Duplicates
    print("\nTesting remove_duplicates...")
    assert remove_duplicates([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]
    assert remove_duplicates([5, 5, 5]) == [5]
    assert remove_duplicates([]) == []
    print("remove_duplicates passed!")

    # 4. Reverse List Inplace
    print("\nTesting reverse_list_inplace...")
    arr1 = [1, 2, 3, 4, 5]
    reverse_list_inplace(arr1)
    assert arr1 == [5, 4, 3, 2, 1]
    
    arr2 = [1, 2]
    reverse_list_inplace(arr2)
    assert arr2 == [2, 1]
    
    arr3 = []
    reverse_list_inplace(arr3)
    assert arr3 == []
    print("reverse_list_inplace passed!")
    
    print("\nAll tests passed successfully!")
