# Lesson 7 Solutions: Sorting

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Merge step
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


def counting_sort(arr):
    if not arr:
        return []
    max_val = max(arr)
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1
        
    sorted_arr = []
    for num, freq in enumerate(count):
        sorted_arr.extend([num] * freq)
    return sorted_arr


if __name__ == "__main__":
    # Test assertions
    test_arr = [38, 27, 43, 3, 9, 82, 10]
    sorted_copy = sorted(test_arr)

    print("Testing selection_sort...")
    arr_sel = test_arr.copy()
    selection_sort(arr_sel)
    assert arr_sel == sorted_copy
    print("selection_sort passed!")

    print("\nTesting merge_sort...")
    arr_merge = merge_sort(test_arr.copy())
    assert arr_merge == sorted_copy
    print("merge_sort passed!")

    print("\nTesting quick_sort...")
    arr_quick = quick_sort(test_arr.copy())
    assert arr_quick == sorted_copy
    print("quick_sort passed!")

    print("\nTesting counting_sort...")
    arr_count = [4, 2, 2, 8, 3, 3, 1]
    assert counting_sort(arr_count) == sorted(arr_count)
    assert counting_sort([]) == []
    print("counting_sort passed!")
    
    print("\nAll tests passed successfully!")
