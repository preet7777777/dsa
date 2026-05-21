# Lesson 6 Solutions: Searching

def linear_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1


def binary_search_iterative(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(arr, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    else:
        return binary_search_recursive(arr, target, low, mid - 1)


def exponential_search(arr, target):
    if not arr:
        return -1
    if arr[0] == target:
        return 0
        
    n = len(arr)
    i = 1
    while i < n and arr[i] <= target:
        i *= 2
        
    # Perform binary search in range [i // 2, min(i, n - 1)]
    low = i // 2
    high = min(i, n - 1)
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


if __name__ == "__main__":
    # Test assertions
    sorted_arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

    print("Testing linear_search...")
    assert linear_search(sorted_arr, 23) == 5
    assert linear_search(sorted_arr, 100) == -1
    print("linear_search passed!")

    print("\nTesting binary_search_iterative...")
    assert binary_search_iterative(sorted_arr, 23) == 5
    assert binary_search_iterative(sorted_arr, 12) == 3
    assert binary_search_iterative(sorted_arr, 99) == -1
    print("binary_search_iterative passed!")

    print("\nTesting binary_search_recursive...")
    assert binary_search_recursive(sorted_arr, 23, 0, len(sorted_arr) - 1) == 5
    assert binary_search_recursive(sorted_arr, 72, 0, len(sorted_arr) - 1) == 8
    assert binary_search_recursive(sorted_arr, 10, 0, len(sorted_arr) - 1) == -1
    print("binary_search_recursive passed!")

    print("\nTesting exponential_search...")
    assert exponential_search(sorted_arr, 23) == 5
    assert exponential_search(sorted_arr, 2) == 0
    assert exponential_search(sorted_arr, 91) == 9
    assert exponential_search(sorted_arr, 15) == -1
    print("exponential_search passed!")
    
    print("\nAll tests passed successfully!")
