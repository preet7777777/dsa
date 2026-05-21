# Lesson 4: Linked Lists

While arrays store elements in contiguous memory, **Linked Lists** store elements in nodes scattered throughout memory. Each node contains a value and a pointer (reference) to the next node.

---

## 1. Memory Representation

In memory, a linked list is represented as:

```
Node A (Head)            Node B                   Node C
[ Value: 10 ]            [ Value: 20 ]            [ Value: 30 ]
[ Next: Address B ] ---> [ Next: Address C ] ---> [ Next: None ]
Memory Addr: 0x400       Memory Addr: 0x750       Memory Addr: 0x120
```

Because elements are non-contiguous:
*   We **cannot** access an element by index in $O(1)$ time. To reach index $i$, we must start at the Head and follow pointers $i$ times ($O(N)$ lookup).
*   However, we can insert or delete elements in $O(1)$ time if we already have a pointer to that position (no element shifting required).

### ML Connection: Graph Layers & Memory Optimization
A neural network's layers can be represented as nodes in a linked chain. In forward propagation, data flows sequentially from Layer $A \to B \to C$. In custom computation graph implementations (like Autograd engines), tracking dynamic dependencies relies on linked nodes containing gradients and pointers back to parent operations.

---

## 2. Types of Linked Lists

1.  **Singly Linked List (SLL)**: Each node points only to the next node.
2.  **Doubly Linked List (DLL)**: Each node has two pointers: `next` and `prev`. This allows traversal in both directions, but increases memory usage.
3.  **Circular Linked List (CSLL / CDLL)**: The last node points back to the Head, forming a cycle. Used in round-robin scheduling algorithms (e.g. distributed model training parameter updates).

---

## 3. Operations & Complexities (Linked List vs Array)

| Operation | Array / Python List | Linked List |
| :--- | :--- | :--- |
| **Search by Value** | $O(N)$ (or $O(\log N)$ if sorted) | $O(N)$ |
| **Access by Index** | $O(1)$ | $O(N)$ |
| **Insert/Delete at Head** | $O(N)$ (requires shifting) | $O(1)$ |
| **Insert/Delete at Tail** | $O(1)$ (amortized) | $O(1)$ if tail pointer exists, else $O(N)$ |
| **Insert/Delete in Middle** | $O(N)$ | $O(1)$ (once position is found) |

---

## 📝 Practice Exercises

Open `lesson4_linked_lists.py` to write your solutions. We will implement basic Singly and Doubly node structures and solve:
1.  **Find the Middle Node**: Find the middle node of a linked list in a single pass (using the Fast & Slow pointer technique).
2.  **Count Nodes in a Circular List**: Count nodes in a list that forms a cycle.
3.  **Sum of Nodes**: Compute the sum of all numerical values in the linked list.
4.  **Min and Max**: Find the minimum and maximum values in a linked list.
