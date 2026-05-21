# Lesson 15: Advanced Graph Algorithms & Computation Graphs

This final lesson covers shortest path algorithms, topological sorting, disjoint sets, and minimum spanning trees.

---

## 1. Shortest Path Algorithms

To find the shortest path between nodes in a **weighted** graph:

1.  **Dijkstra's Algorithm**:
    *   *Usecase*: Single-source shortest path. Works only if edge weights are **non-negative**.
    *   *Mechanism*: Uses a Greedy approach with a **Min-Priority Queue (Heap)** to repeatedly select the node with the minimum distance.
    *   *Complexity*: $O((V + E) \log V)$.
2.  **Bellman-Ford Algorithm**:
    *   *Usecase*: Single-source shortest path. Works with **negative weights** and detects negative weight cycles.
    *   *Complexity*: $O(V \cdot E)$.
3.  **Floyd-Warshall Algorithm**:
    *   *Usecase*: All-pairs shortest path (distance between all pairs of nodes).
    *   *Complexity*: $O(V^3)$ (uses dynamic programming).

---

## 2. Topological Sort (DAGs & Kahn's Algorithm)

A **Directed Acyclic Graph (DAG)** is a directed graph with no cycles.
A **Topological Sort** of a DAG is a linear ordering of vertices such that for every directed edge $U \to V$, vertex $U$ comes before $V$ in the ordering.

### Kahn's Algorithm (BFS-based)
1.  Compute the **in-degree** (number of incoming edges) for every vertex.
2.  Enqueue all vertices with in-degree 0 (nodes with no dependencies).
3.  While the queue is not empty:
    *   Dequeue vertex $U$, add it to the topological order.
    *   For each neighbor $V$ of $U$, decrement its in-degree by 1.
    *   If $V$'s in-degree becomes 0, enqueue it.
4.  If the topological order does not contain all vertices, the graph has a cycle.

### ML Connection: PyTorch Autograd Computation Graphs
In deep learning frameworks (PyTorch, TensorFlow), a neural network model is represented as a DAG.
*   **Nodes**: Operations (addition, matrix multiplication, activation).
*   **Edges**: Tensors flowing from one operation to the next.
During training, PyTorch autograd builds this graph dynamically. To perform **Backpropagation**, the framework must compute gradients in reverse order of operation dependency. It performs a **Topological Sort** on the computation graph to determine the exact scheduling sequence of derivative calculations!

---

## 3. Disjoint Set Union (DSU / Union-Find)

DSU is a data structure that tracks a set of elements partitioned into a number of disjoint (non-overlapping) subsets.
*   **Find**: Determine which subset a particular element belongs to (used for cycle detection).
*   **Union**: Merge two subsets into a single subset.
*   *Optimization*: Path compression and Union by rank reduce operations to nearly $O(1)$ time (technically $O(\alpha(N))$ where $\alpha$ is the inverse Ackermann function).

---

## 4. Minimum Spanning Tree (MST)

An MST is a subset of edges in a connected, weighted, undirected graph that connects all vertices together without any cycles, and with the minimum possible total edge weight.
*   **Kruskal's Algorithm**: Greedy approach sorting edges by weight and using DSU to merge components. ($O(E \log E)$).
*   **Prim's Algorithm**: Greedy approach starting from a root vertex and growing the tree index by index using a Min-Heap. ($O(E \log V)$).

---

## 📝 Practice Exercises

Open `lesson14_15_graphs.py` to write your solutions:
1.  **Topological Sort (Kahn's Algorithm)**: Return the topological sort of a DAG. If a cycle exists, return an empty list.
2.  **Dijkstra's Algorithm**: Compute the shortest path from a source node in a weighted graph.
3.  **Course Schedule (Google Interview Classic)**: Given a list of course prerequisites, determine if it is possible to finish all courses (equivalent to cycle detection in a directed graph).
