# Lesson 7: Sorting Algorithms

Sorting is the process of arranging data into a specific order (ascending or descending).

---

## 1. Classification of Sorting Algorithms

We classify sorting algorithms based on:
1.  **Comparison-based vs. Non-comparison-based**: Comparison sorts compare elements to each other. Their theoretical best time complexity is $O(N \log N)$. Non-comparison sorts (like Counting Sort) use element values as array indexes, which can run in linear $O(N)$ time, but only under specific constraints.
2.  **In-place vs. Out-of-place**: In-place algorithms modify the original array (saving memory: $O(1)$ space). Out-of-place algorithms allocate new memory (e.g., $O(N)$ space).
3.  **Stability**: A sort is stable if it preserves the relative order of equal elements.

---

## 2. Common Sorting Algorithms

### Simple Sorts (Good for small arrays)
*   **Bubble Sort**: Repeatedly swaps adjacent elements if they are in the wrong order. ($Time: O(N^2)$, $Space: O(1)$).
*   **Selection Sort**: Finds the minimum element from the unsorted part and swaps it to the front. ($Time: O(N^2)$, $Space: O(1)$).
*   **Insertion Sort**: Inserts elements into their correct position in a growing sorted subarray. ($Time: O(N^2)$, $Space: O(1)$).

### Divide & Conquer Sorts (High performance)
*   **Merge Sort**: Recursively splits the array in half, sorts the halves, and merges them. Stable. ($Time: O(N \log N)$, $Space: O(N)$).
*   **Quick Sort**: Chooses a "pivot" element, partitions the array such that elements smaller than pivot go left and larger go right, then recursively sorts the partitions. Unstable. ($Time: O(N \log N)$ average, $O(N^2)$ worst case; $Space: O(\log N)$).

### Non-Comparison Sorts
*   **Counting Sort**: Computes frequencies of each integer value within a known range $[0, K]$. ($Time: O(N + K)$, $Space: O(N + K)$). Excellent if keys are integers in a small range.

---

## 3. ML Connection: Non-Maximum Suppression (NMS)
In computer vision object detection (like YOLO), models predict multiple overlapping bounding boxes for the same object, each with a confidence score.
To clean these predictions:
1.  We **sort** all bounding boxes by their confidence scores in descending order ($O(N \log N)$).
2.  We pick the highest scoring box and suppress (discard) any other overlapping boxes with high Intersection over Union (IoU) values.
3.  We repeat this process until all boxes are processed.

Sorting is the computational bottleneck of the NMS post-processing pipeline.

---

## 📝 Practice Exercises

Open `lesson7_sorting.py` to write your solutions:
1.  **Selection Sort**: Implement in-place Selection Sort.
2.  **Merge Sort**: Implement Merge Sort (split and merge).
3.  **Quick Sort**: Implement Quick Sort using partition logic.
4.  **Counting Sort**: Implement Counting Sort for a list of non-negative integers.
