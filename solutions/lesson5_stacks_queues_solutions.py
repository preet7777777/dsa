# Lesson 5 Solutions: Stacks & Queues
from collections import deque

def reverse_string_stack(s):
    stack = list(s)
    output = []
    while stack:
        output.append(stack.pop())
    return "".join(output)


def is_balanced_parentheses(s):
    stack = []
    mapping = {")": "(", "}": "{", "]": "["}
    for char in s:
        if char in mapping:
            top = stack.pop() if stack else '#'
            if mapping[char] != top:
                return False
        elif char in "({[":
            stack.append(char)
    return len(stack) == 0


class QueueUsingStacks:
    def __init__(self):
        self.stack_in = []
        self.stack_out = []

    def enqueue(self, x):
        self.stack_in.append(x)

    def dequeue(self):
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        return self.stack_out.pop() if self.stack_out else None


def reverse_first_k(queue, k):
    if not queue or k <= 0:
        return
    stack = []
    # Pop first k elements and push to stack
    for _ in range(min(k, len(queue))):
        stack.append(queue.popleft())
    # Pop from stack and push to back of queue
    while stack:
        queue.append(stack.pop())
    # Rotate the queue to bring the reversed part back to the front
    for _ in range(len(queue) - k):
        queue.append(queue.popleft())


if __name__ == "__main__":
    # Test assertions
    print("Testing reverse_string_stack...")
    assert reverse_string_stack("ML_Engineer") == "reenignE_LM"
    assert reverse_string_stack("") == ""
    print("reverse_string_stack passed!")

    print("\nTesting is_balanced_parentheses...")
    assert is_balanced_parentheses("{[()]}") is True
    assert is_balanced_parentheses("{[(])}") is False
    assert is_balanced_parentheses("((())") is False
    assert is_balanced_parentheses("") is True
    print("is_balanced_parentheses passed!")

    print("\nTesting QueueUsingStacks...")
    q = QueueUsingStacks()
    q.enqueue(1)
    q.enqueue(2)
    assert q.dequeue() == 1
    q.enqueue(3)
    assert q.dequeue() == 2
    assert q.dequeue() == 3
    print("QueueUsingStacks passed!")

    print("\nTesting reverse_first_k...")
    q_test = deque([10, 20, 30, 40, 50])
    reverse_first_k(q_test, 3)
    assert list(q_test) == [30, 20, 10, 40, 50]
    
    q_empty = deque([])
    reverse_first_k(q_empty, 2)
    assert list(q_empty) == []
    print("reverse_first_k passed!")
    
    print("\nAll tests passed successfully!")
