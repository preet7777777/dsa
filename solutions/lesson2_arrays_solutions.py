# Lesson 2 Solutions: Arrays & Lists

def find_largest(nums):
    if not nums:
        return None
    max_val = nums[0]
    for val in nums[1:]:
        if val > max_val:
            max_val = val
    return max_val


def count_occurrences(nums, target):
    count = 0
    for val in nums:
        if val == target:
            count += 1
    return count


def remove_duplicates(nums):
    seen = set()
    output = []
    for val in nums:
        if val not in seen:
            seen.add(val)
            output.append(val)
    return output


def reverse_list_inplace(nums):
    left = 0
    right = len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


if __name__ == "__main__":
    # Test assertions
    print("Testing find_largest...")
    assert find_largest([1, 5, 3, 9, 2]) == 9
    assert find_largest([-10, -5, -3, -21]) == -3
    assert find_largest([]) is None
    print("find_largest passed!")

    print("\nTesting count_occurrences...")
    assert count_occurrences([1, 2, 3, 2, 2, 4], 2) == 3
    assert count_occurrences([1, 2, 3], 5) == 0
    assert count_occurrences([], 1) == 0
    print("count_occurrences passed!")

    print("\nTesting remove_duplicates...")
    assert remove_duplicates([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]
    assert remove_duplicates([5, 5, 5]) == [5]
    assert remove_duplicates([]) == []
    print("remove_duplicates passed!")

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
