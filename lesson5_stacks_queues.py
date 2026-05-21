# Lesson 5: Stacks & Queues Practice Problems
from collections import deque

def reverse_string_stack(s):
    """
    Reverses a string 's' using a Stack.
    
    Time Complexity: O(N)
    Space Complexity: O(N)
    """
    # TODO: Implement your solution here
    pass


def is_balanced_parentheses(s):
    """
    Checks if brackets in string 's' are balanced.
    The brackets can be '(', ')', '{', '}', '[', ']'.
    Example: "{[()]}" -> True, "{[(])}" -> False
    
    Time Complexity: O(N)
    Space Complexity: O(N)
    """
    # TODO: Implement your solution here
    pass


class QueueUsingStacks:
    """
    Implement a FIFO queue using two LIFO stacks.
    Use lists as stacks (only using append() and pop() operations).
    """
    def __init__(self):
        self.stack_in = []
        self.stack_out = []

    def enqueue(self, x):
        """
        Pushes element x to the back of the queue.
        Time Complexity: O(1)
        """
        # TODO: Implement your solution here
        pass

    def dequeue(self):
        """
        Removes and returns the element from the front of the queue.
        Time Complexity: Amortized O(1)
        """
        # TODO: Implement your solution here
        pass


def reverse_first_k(queue, k):
    """
    Reverses the first K elements of a queue (represented as a collections.deque).
    Leave the rest in their original order.
    Example: queue = deque([1, 2, 3, 4, 5]), K = 3 -> deque([3, 2, 1, 4, 5])
    
    Time Complexity: O(N)
    Space Complexity: O(K)
    """
    # TODO: Implement your solution here
    pass


if __name__ == "__main__":
    # Test cases to verify your solutions
    
    # 1. Reverse String using Stack
    print("Testing reverse_string_stack...")
    assert reverse_string_stack("ML_Engineer") == "reenignE_LM"
    assert reverse_string_stack("") == ""
    print("reverse_string_stack passed!")

    # 2. Balanced Parentheses
    print("\nTesting is_balanced_parentheses...")
    assert is_balanced_parentheses("{[()]}") is True
    assert is_balanced_parentheses("{[(])}") is False
    assert is_balanced_parentheses("((())") is False
    assert is_balanced_parentheses("") is True
    print("is_balanced_parentheses passed!")

    # 3. Queue using Stacks
    print("\nTesting QueueUsingStacks...")
    q = QueueUsingStacks()
    q.enqueue(1)
    q.enqueue(2)
    assert q.dequeue() == 1
    q.enqueue(3)
    assert q.dequeue() == 2
    assert q.dequeue() == 3
    print("QueueUsingStacks passed!")

    # 4. Reverse First K in Queue
    print("\nTesting reverse_first_k...")
    q_test = deque([10, 20, 30, 40, 50])
    reverse_first_k(q_test, 3)
    assert list(q_test) == [30, 20, 10, 40, 50]
    
    q_empty = deque([])
    reverse_first_k(q_empty, 2)
    assert list(q_empty) == []
    print("reverse_first_k passed!")
    
    print("\nAll tests passed successfully!")
