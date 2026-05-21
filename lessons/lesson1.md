# Lesson 1: Complexity Analysis (Big O) & Python Internals

## 1. What is Big O Notation?
In AI/ML and software engineering, we deal with scaling. Big O notation describes the upper bound of how an algorithm's execution time or memory footprint grows as the input size $N$ (e.g., number of data points, features, or sequence length) increases to infinity.

We denote this as $O(f(N))$, where $f(N)$ is the dominant term of the growth rate. We ignore constant factors and lower-order terms. For example, $O(2N^2 + 5N + 10)$ simplifies to $O(N^2)$.

---

## 2. How to Calculate Time Complexity

Time complexity is not about counting seconds (which depends on CPU speed), but counting the **number of basic operations** (comparisons, additions, assignments) the code performs as the input size $N$ grows.

### Step 1: Identify the Input Size ($N$)
What represents the size of the input? For a list, it's the number of elements $N$. For a matrix, it's the number of rows/columns.

### Step 2: Look for Loops
*   **No Loops**: If the code runs straight through without loops or recursion, it is **$O(1)$** (Constant Time).
*   **Single Loop**: If a loop runs $N$ times, and the work inside the loop is simple (like arithmetic or assignments), it is **$O(N)$** (Linear Time).
*   **Nested Loops**: If you have a loop running $N$ times, and inside it is another loop running $N$ times, the code inside runs $N \times N$ times, which is **$O(N^2)$** (Quadratic Time).
*   **Halving Loop**: If a loop cuts the search space in half during every iteration (e.g., dividing a range by 2), the loop runs $\log_2(N)$ times, which is **$O(\log N)$** (Logarithmic Time).

### Step 3: Keep Only the Dominant Term
If you count operations and get $3N^2 + 5N + 10$:
*   Drop constant coefficients (3 and 5 are dropped).
*   Keep only the fastest-growing term ($N^2$ grows much faster than $N$ or $10$).
*   The final complexity is **$O(N^2)$**.

---

## 3. How to Calculate Space Complexity

Space complexity measures how much **additional memory** your code allocates relative to the input size $N$. We do not count the memory of the input itself, only the extra space created.

### Step 1: Look at the Data Structures Created
*   If you only create a few simple variables (like `low`, `high`, `mid`, `total_sum`), it takes the same amount of memory regardless of $N$. This is **$O(1)$** (Constant Space).
*   If you create a new list of size $N$, it requires **$O(N)$** space.
*   If you create a 2D matrix of size $N \times N$, it requires **$O(N^2)$** space.

---

## 4. Common Complexity Classes & ML Equivalents

| Notation | Complexity Name | Growth Rate | ML Context / Example |
| :--- | :--- | :--- | :--- |
| $O(1)$ | Constant | Flat | Retrieving a token embedding vector from an embedding lookup table by index. |
| $O(\log N)$ | Logarithmic | Very Slow | Searching for a nearest neighbor using a KD-Tree/Ball Tree (average case). |
| $O(N)$ | Linear | Proportional | Computing an element-wise activation function (ReLU, Sigmoid) on a tensor of size $N$. |
| $O(N \log N)$ | Linearithmic | Moderately Fast | Sorting prediction scores for Top-K sampling or Non-Maximum Suppression (NMS). |
| $O(N^2)$ | Quadratic | Rapid | Vanilla Self-Attention matrix computation in Transformers ($N$ tokens $\times$ $N$ keys). |
| $O(N^3)$ | Cubic | Extremely Rapid | Naive dense matrix-matrix multiplication (GEMM) of shape $N \times N$. |
| $O(2^N)$ | Exponential | Explosive | Brute-force Neural Architecture Search (NAS) or hyperparameter grid search. |

---

## 5. Space Complexity & ML Memory Footprint
Space complexity refers to the auxiliary memory required by an algorithm during execution, relative to the input size $N$.

### ML Case Study: Training vs. Inference Memory
*   **Inference**: To make a prediction, we only need to pass the input forward through layers. Once a layer's output is passed to the next layer, the previous layer's activations can be discarded. Space complexity is low: $O(\text{max\_layer\_size})$.
*   **Training**: To compute gradients using Backpropagation, we must store the forward activations of *every single layer* in memory until we perform the backward pass.
    *   For a network with $L$ layers, batch size $B$, and hidden dimension $H$, the space complexity of storing activations is $O(L \cdot B \cdot H)$. This is why training requires significantly more GPU memory than inference.

---

## 6. Python Internals: Lists vs. Arrays

Understanding how Python manages memory is essential for writing high-performance ML pipelines.

### Python lists are Dynamic Arrays
Under the hood, a Python list is not a linked list; it is a **dynamic array of pointers** to Python objects.
1.  **Referential Structure**: A list `[1, 2, 3]` doesn't store the integers directly next to each other. It stores memory addresses (pointers) pointing to where the integers `1`, `2`, and `3` are stored in memory.
2.  **Over-allocation**: When you append to a list, Python allocates extra space (capacity) to avoid resizing the array on every append. This makes average append time $O(1)$, but causes a larger memory footprint.
3.  **Memory Overhead**: Because every element is a full Python object (with a type code, reference count, etc.), a Python list of integers consumes about 8 times more memory than a raw C array or a NumPy array.

```python
import sys
import numpy as np

py_list = [i for i in range(1000)]
np_arr = np.arange(1000, dtype=np.int64)

print("Python list size (bytes):", sys.getsizeof(py_list)) # Includes pointer array + object overhead
print("NumPy array size (bytes):", np_arr.nbytes)          # Contiguous block of raw 64-bit integers (8000 bytes)
```

---

## 📝 Practice Exercises Walkthrough

### Exercise 1: Naive Matrix Multiplication
```python
def naive_matrix_multiply(A, B):
    N = len(A)
    C = [[0.0 for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            for k in range(N):
                C[i][j] += A[i][k] * B[k][j]
    return C
```
*   **Time Complexity**: **$O(N^3)$** due to 3 nested loops (`i`, `j`, `k`) each running $N$ times.
*   **Space Complexity**: **$O(N^2)$** due to allocating the 2D list `C` of shape $N \times N$.

### Exercise 2: Binary Search for Hyperparameter Tuning
```python
def search_learning_rate(sorted_lrs, target_lr):
    low = 0
    high = len(sorted_lrs) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_lrs[mid] == target_lr:
            return mid
        elif sorted_lrs[mid] < target_lr:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```
*   **Time Complexity**: **$O(\log N)$** because the list length is halved with each iteration.
*   **Space Complexity**: **$O(1)$** because only single variables (`low`, `high`, `mid`) are created, representing constant memory overhead.
