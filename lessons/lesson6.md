# Lesson 6: Searching Algorithms

Searching is the process of locating a target value within a collection of data.

---

## 1. Linear Search ($O(N)$ Time)

Linear search is the simplest searching algorithm. It starts at the first element and compares each item to the target until a match is found or the collection is exhausted.

### Complexity
*   **Time Complexity**: $O(N)$ in the worst case (the target is at the end or not present).
*   **Space Complexity**: $O(1)$ (no extra space is allocated).

---

## 2. Binary Search ($O(\log N)$ Time)

Binary search is an extremely fast searching algorithm that works **only on sorted collections**. It repeatedly divides the search space in half.

### How it works:
1.  Find the midpoint element: `mid = (low + high) // 2`.
2.  If the midpoint element equals the target, return its index.
3.  If the midpoint is greater than the target, search the left half.
4.  If the midpoint is less than the target, search the right half.
5.  Repeat until `low > high`.

```
Searching for 7 in: [ 1, 3, 4, 6, 7, 8, 10 ]  (low=0, high=6)
                     ^        ^         ^
                    low      mid       high
Since 6 < 7, search the right half (low = mid + 1 = 4, high = 6):
                             [ 7, 8, 10 ]
                               ^   ^   ^
                              low mid high
Since 8 > 7, search the left half (low = 4, high = mid - 1 = 4):
                             [ 7 ]
                               ^
                          low/mid/high
Found at index 4!
```

### ML Connection: Learning Rate & Hyperparameter Tuning
When running line searches or finding optimal boundaries (e.g., searching for the best decision threshold or learning rate in a logarithmic search space like `[1e-5, 1e-4, 1e-3, 1e-2, 1e-1]`), binary search helps locate boundaries in logarithmic steps rather than testing every value linearly.

---

## 3. Exponential Search ($O(\log i)$ Time)

Exponential search is designed for searching in **unsized, infinite, or very large sorted arrays**.
1.  It starts at index 1 and doubles the index (`1, 2, 4, 8, 16...`) until the element at that index is greater than the target.
2.  Once an upper boundary is found, it performs binary search within the range `[index // 2, index]`.

### Complexity
If the target is at index $i$, Exponential Search runs in **$O(\log i)$** time. This is faster than standard binary search if the target is located near the beginning of a massive array.

---

## 📝 Practice Exercises

Open `lesson6_searching.py` to write your solutions:
1.  **Linear Search**: Return the index of target, or -1 if not found.
2.  **Iterative Binary Search**: Search a sorted list for target iteratively.
3.  **Recursive Binary Search**: Search a sorted list for target using recursion.
4.  **Exponential Search**: Implement the range boundary finder followed by binary search.
