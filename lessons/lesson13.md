# Lesson 13: Binary Search Trees (BST) & Space Partitioning

A **Binary Search Tree (BST)** is a binary tree with a special ordering property that enables fast searching, insertion, and deletion.

---

## 1. The BST Ordering Property

For every node $X$ in the tree:
1.  All values in $X$'s **left subtree** are strictly less than $X$'s value.
2.  All values in $X$'s **right subtree** are strictly greater than $X$'s value.

```
       8
     /   \
    3     10
   / \      \
  1   6      14
```

### Complexities of BST Operations

| Operation | Average Case | Worst Case (Skewed Tree) |
| :--- | :--- | :--- |
| **Search** | $O(\log N)$ | $O(N)$ |
| **Insertion** | $O(\log N)$ | $O(N)$ |
| **Deletion** | $O(\log N)$ | $O(N)$ |

*   **Self-Balancing BSTs** (like AVL trees or Red-Black trees) guarantee $O(\log N)$ performance by dynamically rearranging themselves to prevent skewed (line-like) shapes.

---

## 2. ML Connection: KD-Trees & Nearest Neighbor Search

In K-Nearest Neighbors (KNN) classification, finding the closest data point in a dataset of size $N$ with $D$ features naive comparison takes $O(N \cdot D)$ time. For millions of data points, this is extremely slow.

To optimize this, we partition the high-dimensional space using trees:
1.  **KD-Tree (K-Dimensional Tree)**: A binary tree where each node splits the space along a specific dimension (e.g. splitting first by feature $X_1$, then its children split by feature $X_2$, etc.).
2.  **Ball Tree**: Partitions space into nested hyperspheres (better suited for higher dimensions).

Querying a KD-Tree/Ball Tree allows us to find the nearest neighbors in **$O(\log N)$** time by pruning entire branches (sub-spaces) that are mathematically guaranteed to be too far from our query point.

---

## 📝 Practice Exercises

Open `lesson12_13_trees.py` to write your solutions:
1.  **Search in BST**: Search for a target value in a BST.
2.  **Validate BST**: Given the root of a binary tree, determine if it is a valid BST.
3.  **Lowest Common Ancestor (LCA)**: Find the lowest common ancestor of two nodes in a BST.
4.  **Kth Smallest Element in BST**: Find the $K$-th smallest element in a BST.
