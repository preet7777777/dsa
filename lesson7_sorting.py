# Lesson 7: Sorting Practice Problems

def selection_sort(arr):
    """
    Sorts 'arr' in-place using Selection Sort.
    
    Time Complexity: O(N^2)
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


def merge_sort(arr):
    """
    Sorts 'arr' using Merge Sort and returns a sorted list.
    
    Time Complexity: O(N log N)
    Space Complexity: O(N)
    """
    # TODO: Implement your solution here
    pass


def quick_sort(arr):
    """
    Sorts 'arr' using Quick Sort and returns a sorted list.
    
    Time Complexity: O(N log N) average, O(N^2) worst case
    Space Complexity: O(log N) due to recursive stack
    """
    # TODO: Implement your solution here
    pass


def counting_sort(arr):
    """
    Sorts 'arr' of non-negative integers using Counting Sort.
    Assume elements are in the range [0, max(arr)].
    Returns a sorted list.
    
    Time Complexity: O(N + K) where K is the maximum element in arr
    Space Complexity: O(N + K)
    """
    # TODO: Implement your solution here
    pass


if __name__ == "__main__":
    # Test cases to verify your solutions
    import random
    
    test_arr = [38, 27, 43, 3, 9, 82, 10]
    sorted_copy = sorted(test_arr)

    # 1. Selection Sort
    print("Testing selection_sort...")
    arr_sel = test_arr.copy()
    selection_sort(arr_sel)
    assert arr_sel == sorted_copy
    print("selection_sort passed!")

    # 2. Merge Sort
    print("\nTesting merge_sort...")
    arr_merge = merge_sort(test_arr.copy())
    assert arr_merge == sorted_copy
    print("merge_sort passed!")

    # 3. Quick Sort
    print("\nTesting quick_sort...")
    arr_quick = quick_sort(test_arr.copy())
    assert arr_quick == sorted_copy
    print("quick_sort passed!")

    # 4. Counting Sort
    print("\nTesting counting_sort...")
    arr_count = [4, 2, 2, 8, 3, 3, 1]
    assert counting_sort(arr_count) == sorted(arr_count)
    assert counting_sort([]) == []
    print("counting_sort passed!")
    
    print("\nAll tests passed successfully!")
