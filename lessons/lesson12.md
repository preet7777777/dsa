# Lesson 12: Trees & Traversals

A **Tree** is a hierarchical, non-linear data structure consisting of nodes connected by edges. Unlike graphs, trees are acyclic (no cycles) and have a single "Root" node.

---

## 1. Terminology

*   **Root**: The topmost node of the tree (no parent).
*   **Parent/Child**: Node $A$ is the parent of $B$ if there is an edge from $A \to B$.
*   **Leaf**: A node with no children.
*   **Depth of a Node**: Number of edges from the Root to the node.
*   **Height of a Tree**: The maximum depth among all nodes (length of the longest path from Root to a leaf).

---

## 2. Binary Trees & Traversals

A **Binary Tree** is a tree where each node has at most two children, referred to as the `left` child and the `right` child.

```
      1  (Root)
    /   \
   2     3
  / \
 4   5   (Leaves)
```

To visit every node in a tree, we use **Traversals**. There are two primary traversal strategies:

### A. Depth-First Search (DFS)
DFS visits nodes by going as deep as possible along each branch before backtracking. It is implemented recursively.
1.  **Preorder Traversal** (Root $\to$ Left $\to$ Right)
    *   *Order*: `[1, 2, 4, 5, 3]`
2.  **Inorder Traversal** (Left $\to$ Root $\to$ Right)
    *   *Order*: `[4, 2, 5, 1, 3]` (Note: For Binary Search Trees, Inorder traversal yields elements in sorted order!).
3.  **Postorder Traversal** (Left $\to$ Right $\to$ Root)
    *   *Order*: `[4, 5, 2, 3, 1]`

### B. Breadth-First Search (BFS) / Level Order Traversal
BFS visits all nodes at the current depth (level) before moving to nodes at the next depth level.
*   *Order*: `[1, 2, 3, 4, 5]`
*   *Implementation*: Implemented iteratively using a **Queue**.

---

## 3. ML Connection: Decision Trees & Autoregressive Decoding

1.  **Decision Tree Inference**: To make a classification or regression prediction, an input feature vector is passed down the decision tree. At each node, a feature threshold is evaluated (e.g., `age > 30`), and the vector traverses to the left or right child recursively until it reaches a leaf node (holding the class prediction).
2.  **Hierarchical Softmax**: In NLP word embedding algorithms (like Word2Vec), computing the softmax over a vocabulary of 1 million tokens is slow ($O(V)$). Instead, we organize tokens as leaf nodes in a binary tree. To compute the probability of a token, we traverse from Root to leaf, turning a $O(V)$ calculation into an $O(\log V)$ path probability calculation.

---

## 📝 Practice Exercises

Open `lesson12_13_trees.py` to write your solutions for Lessons 12 and 13:
1.  **Inorder Traversal**: Implement recursive inorder traversal.
2.  **Level Order Traversal**: Implement Level Order Traversal using a Queue.
3.  **Calculate Depth of Tree**: Find the maximum depth (height) of a binary tree.
