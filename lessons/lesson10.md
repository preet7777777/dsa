# Lesson 10: Problem-Solving Patterns I (Pointers & Windows)

In coding interviews, recognizing the structure of a problem is key. Using standard pointer and window patterns can reduce brute-force $O(N^2)$ solutions to linear $O(N)$ solutions.

---

## 1. Sliding Window Pattern

This pattern is used when we are asked to analyze a subsegment (subarray or substring) of a larger array/string that matches a specific criteria.

Instead of recalculating the criteria for every possible subsegment from scratch (which is $O(N^2)$), we maintain a **window** using two boundaries (left and right pointers) and slide the window to the right, adding new elements on the right and removing old elements from the left ($O(N)$).

### Types of Sliding Windows
1.  **Fixed Size**: The window width $K$ is constant.
    *   *Example*: Find the maximum sum of $K$ consecutive elements.
2.  **Dynamic Size**: The window grows or shrinks based on constraints.
    *   *Example*: Find the longest substring with no repeating characters.

### ML Connection: Convolutional Kernels & Strided Windows
In Convolutional Neural Networks (CNNs), a kernel (filter) slides across an input image. This is a 2D sliding window operation. Understanding boundary updates, strides, and window adjustments is mathematically identical to sliding window code patterns.

---

## 2. Two Pointers Pattern

This pattern uses two indexes that move toward each other (or in the same direction) to process elements in a sorted collection.

### Common Variants
1.  **Opposite Direction**: One pointer starts at the beginning (`left = 0`), and the other starts at the end (`right = len - 1`). They move toward the center.
    *   *Example*: Finding a pair in a sorted array that sums to a target (Two Sum Sorted).
2.  **Same Direction**: Pointers move at different speeds (e.g., `write` and `read` pointers to modify an array in-place).
    *   *Example*: Removing duplicates from a sorted array.

---

## 3. Fast & Slow Pointers (Tortoise & Hare)

This pattern uses two pointers moving at different speeds through a linked list or array.

*   `slow` pointer moves 1 step at a time (`slow = slow.next`).
*   `fast` pointer moves 2 steps at a time (`fast = fast.next.next`).

### Core Applications
1.  **Cycle Detection**: If a cycle exists, the `fast` pointer will eventually wrap around and meet the `slow` pointer inside the cycle. If no cycle exists, `fast` will reach the end (`None`).
2.  **Finding Cycle Start**: After detecting a cycle, resetting one pointer to the head and moving both pointers 1 step at a time will cause them to meet at the start of the cycle.

---

## 📝 Practice Exercises

Open `lesson10_11_patterns.py` to write your solutions:
1.  **Maximum Sum Subarray of Size K**: Find the maximum sum of any contiguous subarray of size $K$.
2.  **Longest Substring Without Repeating Characters**: Find the length of the longest substring without duplicate characters.
3.  **Two Sum Target (Sorted)**: Given a sorted array, find two indices that add up to a target using two pointers.
4.  **Detect Cycle in Linked List**: Return `True` if a linked list contains a cycle, else `False`.
