# Lesson 10 & 11: Problem-Solving Patterns Practice Problems
from collections import deque

# ==========================================
# Lesson 10: Pointers & Windows
# ==========================================

def max_sum_subarray_k(nums, k):
    """
    Finds the maximum sum of any contiguous subarray of size K.
    Solve in O(N) time using a fixed-size Sliding Window.
    """
    # TODO: Implement your solution here
    pass


def longest_substring_no_repeats(s):
    """
    Finds the length of the longest substring without repeating characters.
    Solve in O(N) time using a dynamic-size Sliding Window.
    """
    # TODO: Implement your solution here
    pass


def two_sum_sorted(nums, target):
    """
    Given a sorted array of integers 'nums' and a 'target', 
    find two numbers such that they add up to target.
    Return their indices (0-indexed).
    Solve in O(N) time and O(1) space using Two Pointers.
    """
    # TODO: Implement your solution here
    pass


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def has_cycle(head):
    """
    Given head, the head of a linked list, determine if the linked list has a cycle in it.
    Solve in O(N) time and O(1) space using Fast & Slow Pointers.
    """
    # TODO: Implement your solution here
    pass


# ==========================================
# Lesson 11: Prefix Sums, Greedy & Search
# ==========================================

def subarray_sum_equals_k(nums, k):
    """
    Given an array of integers 'nums' and integer 'k', 
    return the total number of continuous subarrays whose sum equals to 'k'.
    Solve in O(N) time using Prefix Sum and a Hash Map (dictionary).
    """
    # TODO: Implement your solution here
    pass


def can_jump(nums):
    """
    Given an array of non-negative integers 'nums', you are initially positioned at the first index.
    Each element in the array represents your maximum jump length at that position.
    Determine if you are able to reach the last index.
    Solve in O(N) time and O(1) space using a Greedy approach.
    """
    # TODO: Implement your solution here
    pass


def search_range(nums, target):
    """
    Given an array of integers 'nums' sorted in non-decreasing order, 
    find the starting and ending position of a given 'target' value.
    If target is not found in the array, return [-1, -1].
    Solve in O(log N) time using Binary Search on Answer / Boundaries.
    """
    # TODO: Implement your solution here
    pass


# Helper to build a linked list with a cycle for testing has_cycle
def build_linked_list_with_cycle(arr, pos):
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    cycle_node = None
    if pos == 0:
        cycle_node = head
        
    for i, val in enumerate(arr[1:]):
        curr.next = ListNode(val)
        curr = curr.next
        if i + 1 == pos:
            cycle_node = curr
            
    if pos != -1:
        curr.next = cycle_node
    return head


if __name__ == "__main__":
    # Test cases to verify your solutions
    
    # 1. Max Sum Subarray of size K
    print("Testing max_sum_subarray_k...")
    assert max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_sum_subarray_k([2, 3, 4, 1, 5], 2) == 7
    print("max_sum_subarray_k passed!")

    # 2. Longest Substring Without Repeating Characters
    print("\nTesting longest_substring_no_repeats...")
    assert longest_substring_no_repeats("abcabcbb") == 3
    assert longest_substring_no_repeats("bbbbb") == 1
    assert longest_substring_no_repeats("pwwkew") == 3
    print("longest_substring_no_repeats passed!")

    # 3. Two Sum Sorted
    print("\nTesting two_sum_sorted...")
    assert two_sum_sorted([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum_sorted([2, 3, 4], 6) == [0, 2]
    print("two_sum_sorted passed!")

    # 4. Detect Cycle in Linked List
    print("\nTesting has_cycle...")
    list_cycle = build_linked_list_with_cycle([3, 2, 0, -4], 1)
    assert has_cycle(list_cycle) is True
    list_no_cycle = build_linked_list_with_cycle([1, 2], -1)
    assert has_cycle(list_no_cycle) is False
    print("has_cycle passed!")

    # 5. Subarray Sum Equals K
    print("\nTesting subarray_sum_equals_k...")
    assert subarray_sum_equals_k([1, 1, 1], 2) == 2
    assert subarray_sum_equals_k([1, 2, 3], 3) == 2
    print("subarray_sum_equals_k passed!")

    # 6. Jump Game
    print("\nTesting can_jump...")
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False
    print("can_jump passed!")

    # 7. Search Range (First & Last Occurrence)
    print("\nTesting search_range...")
    assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
    assert search_range([], 0) == [-1, -1]
    print("search_range passed!")
    
    print("\nAll tests passed successfully!")
