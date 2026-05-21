# Lesson 5: Stacks & Queues

Stacks and Queues are linear data structures with specific rules governing how elements are inserted and removed.

---

## 1. Stacks (LIFO - Last In, First Out)

A stack acts like a stack of plates: the last plate you place on top is the first plate you remove.

### Core Operations
*   **Push**: Add element to the top ($O(1)$).
*   **Pop**: Remove and return element from the top ($O(1)$).
*   **Peek**: Look at the top element without removing it ($O(1)$).

```
Stack Growth:
[ 30 ]  <- Top (Last element added)
[ 20 ]
[ 10 ]  <- Bottom
```

### ML Connection: The Call Stack & Backpropagation
During model training, the computer's CPU/GPU uses a **call stack** to execute functions. When executing neural network layers sequentially in the forward pass, layer activations are pushed onto a memory stack. In backpropagation, the gradients are calculated in reverse order by popping activation states off the stack (LIFO).

---

## 2. Queues (FIFO - First In, First Out)

A queue acts like a line at a ticket counter: the first person to join the queue is the first to be served.

### Core Operations
*   **Enqueue**: Add element to the back ($O(1)$).
*   **Dequeue**: Remove and return element from the front ($O(1)$).

```
Queue Flow:
Front [ 10 ] <--- [ 20 ] <--- [ 30 ] Back (Enqueue here)
  ^
(Dequeue here)
```

### ML Connection: Asynchronous Batching & Replay Buffers
1.  **PyTorch DataLoaders**: When training large models, we load data asynchronously on CPU worker threads while the GPU processes training batches. The CPU threads enqueue batches into a queue, and the GPU dequeues them. This prevents the GPU from sitting idle (starvation).
2.  **RL Replay Buffers**: In Deep Q-Learning (DQN), agents store experience tuples `(s, a, r, s')` in a fixed-size queue called a **Replay Buffer**. We use a **Double-Ended Queue (Deque)**, where we enqueue new experiences at the back, and once capacity is exceeded, old experiences are automatically discarded from the front.

---

## 3. Implementation in Python

While you *can* use standard Python lists as stacks (`list.append` and `list.pop`), lists are not efficient as queues. Doing `list.pop(0)` (removing from the front) takes $O(N)$ time because all remaining elements must shift.

To implement a highly efficient queue in Python, use `collections.deque` (double-ended queue), which supports $O(1)$ appends and pops from both ends.

```python
from collections import deque

# Stack Implementation
stack = deque()
stack.append(1) # Push
stack.pop()     # Pop

# Queue Implementation
queue = deque()
queue.append(1)    # Enqueue
queue.popleft()    # Dequeue
```

---

## 📝 Practice Exercises

Open `lesson5_stacks_queues.py` to write your solutions:
1.  **Reverse a String using Stack**: Use a stack structure to reverse a string.
2.  **Balanced Parentheses**: Given a string containing brackets `()`, `{}`, `[]`, determine if it is balanced using a stack.
3.  **Queue using Stack**: Implement a FIFO queue using two LIFO stacks.
4.  **Reverse First K Elements in a Queue**: Reverse only the first $K$ elements in a queue while maintaining the order of the rest.
