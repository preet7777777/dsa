# Lesson 11: Problem-Solving Patterns II (Prefix Sums, Greedy & Search)

This lesson covers three more high-frequency problem-solving patterns: Prefix Sum, Greedy Algorithms, and Binary Search boundary matching.

---

## 1. Prefix Sum Pattern

A **Prefix Sum** involves creating an auxiliary array where each element at index $i$ stores the sum of all elements in the input array from index $0$ to $i$.

```
Input Array:   [ 1,  2,  3,  4,  5 ]
Prefix Sums:   [ 1,  3,  6, 10, 15 ]
```

### Why it is useful: $O(1)$ Range Queries
To find the sum of any subarray from index $L$ to $R$, instead of looping through all elements (which takes $O(R - L)$ time), we use:
$$\text{Sum}(L, R) = \text{PrefixSum}[R] - \text{PrefixSum}[L-1]$$
This reduces range queries to **$O(1)$** time!

### ML Connection: Cumulative Distribution Functions (CDF)
In LLM generation, we compute the logits (probabilities) for all vocabulary tokens. In **Nucleus (Top-p) Sampling**, we sort the tokens by probability and compute the **prefix sums** of their probabilities (the Cumulative Distribution Function). We then select only the top tokens whose cumulative sum is less than or equal to $p$ (e.g., $p = 0.9$).

---

## 2. Greedy Algorithms

A **Greedy Algorithm** builds up a solution piece by piece, always choosing the next piece that offers the most obvious and immediate benefit ("local optimum").

*   Greedy algorithms are fast ($O(N \log N)$ or $O(N)$) but do not always yield the globally optimal solution.
*   *Examples*: Activity selection, minimum railway platforms, jump game, fractional knapsack.

### ML Connection: Greedy Decoding in LLMs
When generating text from a language model, **Greedy Decoding** selects the token with the absolute highest probability at each step. While simple and fast, it can lead to repetitive or suboptimal sentences because it doesn't plan ahead. (To improve this, we use Beam Search, which is a tree-based greedy search).

---

## 3. Binary Search Pattern (Search Range)

Standard binary search finds a value. The **Binary Search Pattern** is used to find boundary points:
*   First or last occurrence of a duplicate element in a sorted array.
*   Minimizing or maximizing a target parameter under constraints (e.g. search space of answers). This is often called **Binary Search on Answer**.

---

## 📝 Practice Exercises

Open `lesson10_11_patterns.py` to write your solutions for both Lesson 10 and 11:
1.  **Subarray Sum Equals K**: Find the total number of continuous subarrays whose sum equals $K$ using Prefix Sum + Hashing in $O(N)$ time.
2.  **Jump Game**: Given an array where each element represents your max jump length from that position, determine if you can reach the last index using a Greedy approach.
3.  **First and Last Occurrence**: Given a sorted array with duplicates, find the first and last position of a target value in $O(\log N)$ time.
