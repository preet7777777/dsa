# Lesson 4: Linked Lists Practice Problems
# Implement the helper functions below to manipulate linked lists.

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def find_middle_node(head):
    """
    Finds and returns the middle Node of a linked list.
    If there are two middle nodes (even length), return the second middle node.
    Use the Fast and Slow Pointer technique:
      - Slow moves 1 step at a time
      - Fast moves 2 steps at a time
      - When Fast reaches the end, Slow is at the middle.
      
    Time Complexity: O(N) - single pass
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


def count_circular_nodes(head):
    """
    Counts the number of nodes in a Circular Singly Linked List (CSLL).
    Note: The last node points back to the head node. If empty, return 0.
    
    Time Complexity: O(N)
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


def sum_linked_list(head):
    """
    Computes the sum of all values in the linked list. If empty, return 0.
    
    Time Complexity: O(N)
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


def find_min_max(head):
    """
    Finds and returns a tuple (min_val, max_val) in a linked list.
    If the list is empty, return (None, None).
    
    Time Complexity: O(N)
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


# Helper function to build a linked list from a python list
def build_linked_list(arr):
    if not arr:
        return None
    head = Node(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = Node(val)
        curr = curr.next
    return head


if __name__ == "__main__":
    # Test cases to verify your solutions
    
    # 1. Find Middle Node
    print("Testing find_middle_node...")
    # Odd length: [1, 2, 3, 4, 5] -> Middle is 3
    list1 = build_linked_list([1, 2, 3, 4, 5])
    mid1 = find_middle_node(list1)
    assert mid1 is not None and mid1.val == 3
    
    # Even length: [1, 2, 3, 4] -> Middle is 3 (second middle)
    list2 = build_linked_list([1, 2, 3, 4])
    mid2 = find_middle_node(list2)
    assert mid2 is not None and mid2.val == 3
    
    # Single element
    list3 = build_linked_list([10])
    mid3 = find_middle_node(list3)
    assert mid3 is not None and mid3.val == 10
    
    assert find_middle_node(None) is None
    print("find_middle_node passed!")

    # 2. Count Circular Nodes
    print("\nTesting count_circular_nodes...")
    # Build a circular list: 1 -> 2 -> 3 -> 1
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node1.next = node2
    node2.next = node3
    node3.next = node1 # Complete circle
    assert count_circular_nodes(node1) == 3
    assert count_circular_nodes(None) == 0
    print("count_circular_nodes passed!")

    # 3. Sum Linked List
    print("\nTesting sum_linked_list...")
    list_sum = build_linked_list([10, 20, 30, 40])
    assert sum_linked_list(list_sum) == 100
    assert sum_linked_list(None) == 0
    print("sum_linked_list passed!")

    # 4. Find Min Max
    print("\nTesting find_min_max...")
    list_min_max = build_linked_list([15, 3, 42, 9, 27])
    assert find_min_max(list_min_max) == (3, 42)
    assert find_min_max(None) == (None, None)
    print("find_min_max passed!")
    
    print("\nAll tests passed successfully!")
