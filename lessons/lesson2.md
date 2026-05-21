# Lesson 2: Arrays & Lists

In AI/ML, arrays and lists are the most fundamental data structures. Every model's input features, parameters (weights and biases), and hidden activations are stored in multi-dimensional arrays (tensors).

---

## 1. Computer Memory Layout & Contiguity

An **Array** is a collection of elements of the same data type stored in **contiguous** (adjacent) memory locations.

```
Logical Index:    0     1     2     3
Memory Address: 1000  1008  1016  1024  (assuming 64-bit/8-byte floats)
Value:          [0.5,  1.2, -0.3,  4.1]
```

### Why Contiguous Memory Matters: Cache Locality
CPUs/GPUs do not read bytes one by one from RAM. Instead, they read blocks of memory (Cache Lines) into fast CPU Cache (L1, L2, L3).
*   If data is stored contiguously (like a NumPy array), reading the first element automatically loads the next few elements into cache. Accessing them is extremely fast.
*   If data is scattered (like a standard Python list of objects), accessing elements results in **Cache Misses**, which slows down performance significantly.

---

## 2. Python Lists vs. NumPy Arrays

| Feature | Python List | NumPy Array / Tensor |
| :--- | :--- | :--- |
| **Homogeneity** | Heterogeneous (can store mixed types like `[1, "cat", 0.5]`). | Homogeneous (all elements must be the same type, e.g., `float32`). |
| **Storage** | Array of pointers referencing objects located elsewhere in memory. | Contiguous raw block of data. |
| **Memory Efficiency** | Low (heavy metadata overhead per element). | High (no pointer overhead, compact). |
| **Performance** | Slow (requires pointer dereferencing and type checking). | Extremely fast (supports vectorization, SIMD instructions). |

---

## 3. The Secret of PyTorch/NumPy: Strides and Reshaping

How do NumPy and PyTorch represent 2D or 3D tensors in contiguous 1D memory? They use **Strides**.
A **stride** is the number of bytes to step in each dimension to find the next element.

Suppose we have a $2 \times 3$ matrix of 64-bit floats (8 bytes each):
```python
matrix = [[1.0, 2.0, 3.0],
          [4.0, 5.0, 6.0]]
```
In raw memory, it is stored as a 1D sequence: `[1.0, 2.0, 3.0, 4.0, 5.0, 6.0]`.
*   **Shape**: `(2, 3)`
*   **Strides**: `(24, 8)`
    *   To move down 1 row (dimension 0), we step $3 \times 8 = 24$ bytes.
    *   To move right 1 column (dimension 1), we step $1 \times 8 = 8$ bytes.

### Why this is powerful for ML: $O(1)$ Transpose & Reshape
When you call `matrix.T` (transpose) in NumPy or PyTorch:
*   The system **does not copy** or move any values in memory.
*   It simply swaps the strides metadata: `Strides` becomes `(8, 24)` and `Shape` becomes `(3, 2)`.
*   This makes the operation **$O(1)$** time and space complexity! This is known as a **view**.

---

## 4. Complexity of Common List Operations

For standard Python lists (dynamic arrays):

| Operation | Time Complexity | Notes |
| :--- | :--- | :--- |
| **Access by index** (`list[i]`) | $O(1)$ | Direct memory address math: `address = start + i * size`. |
| **Append** (`list.append(x)`) | $O(1)$ (Amortized) | Fast, unless the dynamic array runs out of capacity and needs to reallocate. |
| **Insert/Delete at Beginning** | $O(N)$ | Requires shifting all $N$ subsequent elements in memory. |
| **Insert/Delete in Middle** | $O(N)$ | Requires shifting a fraction of $N$ elements. |
| **Search (Unsorted list)** | $O(N)$ | Must scan elements one by one in the worst case. |

---

## 📝 Practice Exercises

We will implement basic list operations *without* using built-in helper functions (like `max()`, `count()`, `.reverse()`, or `set()`) to build algorithm design skills.

Open `lesson2_arrays.py` to write your solutions for:
1.  **Find the Largest Number**: Find the maximum element in a list in $O(N)$ time and $O(1)$ auxiliary space.
2.  **Count Occurrences**: Count how many times target $X$ appears in a list.
3.  **Remove Duplicates**: Remove duplicates from a list while keeping the order (in $O(N)$ time).
4.  **Reverse a List**: Reverse a list *in-place* (modifying the original list, $O(1)$ auxiliary space).
