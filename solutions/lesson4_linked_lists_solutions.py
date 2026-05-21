# Lesson 4 Solutions: Linked Lists

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def find_middle_node(head):
    if not head:
        return None
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def count_circular_nodes(head):
    if not head:
        return 0
    curr = head
    count = 0
    while True:
        count += 1
        curr = curr.next
        if curr == head or curr is None:
            break
    return count


def sum_linked_list(head):
    total = 0
    curr = head
    while curr:
        total += curr.val
        curr = curr.next
    return total


def find_min_max(head):
    if not head:
        return (None, None)
    min_val = head.val
    max_val = head.val
    curr = head.next
    while curr:
        if curr.val < min_val:
            min_val = curr.val
        if curr.val > max_val:
            max_val = curr.val
        curr = curr.next
    return (min_val, max_val)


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
    # Test assertions
    print("Testing find_middle_node...")
    list1 = build_linked_list([1, 2, 3, 4, 5])
    mid1 = find_middle_node(list1)
    assert mid1 is not None and mid1.val == 3
    
    list2 = build_linked_list([1, 2, 3, 4])
    mid2 = find_middle_node(list2)
    assert mid2 is not None and mid2.val == 3
    
    list3 = build_linked_list([10])
    mid3 = find_middle_node(list3)
    assert mid3 is not None and mid3.val == 10
    
    assert find_middle_node(None) is None
    print("find_middle_node passed!")

    print("\nTesting count_circular_nodes...")
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node1.next = node2
    node2.next = node3
    node3.next = node1
    assert count_circular_nodes(node1) == 3
    assert count_circular_nodes(None) == 0
    print("count_circular_nodes passed!")

    print("\nTesting sum_linked_list...")
    list_sum = build_linked_list([10, 20, 30, 40])
    assert sum_linked_list(list_sum) == 100
    assert sum_linked_list(None) == 0
    print("sum_linked_list passed!")

    print("\nTesting find_min_max...")
    list_min_max = build_linked_list([15, 3, 42, 9, 27])
    assert find_min_max(list_min_max) == (3, 42)
    assert find_min_max(None) == (None, None)
    print("find_min_max passed!")
    
    print("\nAll tests passed successfully!")
