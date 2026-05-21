# Lesson 10 & 11 Solutions: Problem-Solving Patterns
from collections import deque

# ==========================================
# Lesson 10: Pointers & Windows
# ==========================================

def max_sum_subarray_k(nums, k):
    if not nums or k <= 0 or k > len(nums):
        return 0
    window_sum = sum(nums[:k])
    max_sum = window_sum
    for i in range(len(nums) - k):
        window_sum = window_sum - nums[i] + nums[i + k]
        max_sum = max(max_sum, window_sum)
    return max_sum


def longest_substring_no_repeats(s):
    char_set = set()
    left = 0
    max_len = 0
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_len = max(max_len, right - left + 1)
    return max_len


def two_sum_sorted(nums, target):
    left = 0
    right = len(nums) - 1
    while left < right:
        curr_sum = nums[left] + nums[right]
        if curr_sum == target:
            return [left, right]
        elif curr_sum < target:
            left += 1
        else:
            right -= 1
    return []


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def has_cycle(head):
    if not head:
        return False
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False


# ==========================================
# Lesson 11: Prefix Sums, Greedy & Search
# ==========================================

def subarray_sum_equals_k(nums, k):
    prefix_counts = {0: 1}
    curr_sum = 0
    count = 0
    for num in nums:
        curr_sum += num
        if curr_sum - k in prefix_counts:
            count += prefix_counts[curr_sum - k]
        prefix_counts[curr_sum] = prefix_counts.get(curr_sum, 0) + 1
    return count


def can_jump(nums):
    max_reachable = 0
    for i, num in enumerate(nums):
        if i > max_reachable:
            return False
        max_reachable = max(max_reachable, i + num)
    return True


def search_range(nums, target):
    def find_boundary(find_first):
        low = 0
        high = len(nums) - 1
        boundary = -1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                boundary = mid
                if find_first:
                    high = mid - 1
                else:
                    low = mid + 1
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return boundary
        
    return [find_boundary(True), find_boundary(False)]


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
    # Test assertions
    print("Testing max_sum_subarray_k...")
    assert max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_sum_subarray_k([2, 3, 4, 1, 5], 2) == 7
    print("max_sum_subarray_k passed!")

    print("\nTesting longest_substring_no_repeats...")
    assert longest_substring_no_repeats("abcabcbb") == 3
    assert longest_substring_no_repeats("bbbbb") == 1
    assert longest_substring_no_repeats("pwwkew") == 3
    print("longest_substring_no_repeats passed!")

    print("\nTesting two_sum_sorted...")
    assert two_sum_sorted([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum_sorted([2, 3, 4], 6) == [0, 2]
    print("two_sum_sorted passed!")

    print("\nTesting has_cycle...")
    list_cycle = build_linked_list_with_cycle([3, 2, 0, -4], 1)
    assert has_cycle(list_cycle) is True
    list_no_cycle = build_linked_list_with_cycle([1, 2], -1)
    assert has_cycle(list_no_cycle) is False
    print("has_cycle passed!")

    print("\nTesting subarray_sum_equals_k...")
    assert subarray_sum_equals_k([1, 1, 1], 2) == 2
    assert subarray_sum_equals_k([1, 2, 3], 3) == 2
    print("subarray_sum_equals_k passed!")

    print("\nTesting can_jump...")
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False
    print("can_jump passed!")

    print("\nTesting search_range...")
    assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
    assert search_range([], 0) == [-1, -1]
    print("search_range passed!")
    
    print("\nAll tests passed successfully!")
