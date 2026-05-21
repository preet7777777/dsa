# Lesson 14: Graph Representations & Traversals

A **Graph** is a non-linear data structure consisting of a set of objects (called **Vertices** or Nodes) connected by links (called **Edges**).

---

## 1. Graph Terminology & Types

*   **Directed vs. Undirected**:
    *   *Directed (Digraph)*: Edges have a direction (e.g., $A \to B$ means you can travel from $A$ to $B$, but not $B$ to $A$).
    *   *Undirected*: Edges are bidirectional (e.g., $A \leftrightarrow B$).
*   **Weighted vs. Unweighted**:
    *   *Weighted*: Edges have a cost/distance value associated with them (e.g. road distances or neural weights).
*   **Cycle**: A path that starts and ends at the same node. A graph with no cycles is called **Acyclic**.

---

## 2. Memory Representations

How do we represent a graph of $V$ vertices and $E$ edges in computer memory?

### A. Adjacency Matrix
A 2D array of size $V \times V$ where `matrix[i][j] = 1` (or the edge weight) if an edge exists from $i$ to $j$.
*   *Pros*: $O(1)$ lookup to check if edge $(i, j)$ exists.
*   *Cons*: Takes $O(V^2)$ memory, which is highly inefficient for sparse graphs (graphs with few edges).

### B. Adjacency List
An array of lists of size $V$, where list `i` stores all vertices adjacent to vertex `i`.
*   *Pros*: Space-efficient ($O(V + E)$), which is the standard representation for most graph algorithms.
*   *Cons*: Checking if edge $(i, j)$ exists takes $O(\text{degree}(i))$ time (scanning the list).

---

## 3. Graph Traversals

To explore a graph, we must visit all vertices. We track a `visited` set to avoid infinite loops since graphs can contain cycles.

### A. Depth-First Search (DFS)
*   *Mechanism*: Uses recursion (stack) to go as deep along a branch as possible.
*   *Application*: Cycle detection, path finding, connectivity components.

### B. Breadth-First Search (BFS)
*   *Mechanism*: Uses a queue to explore neighbors level-by-level.
*   *Application*: Finding the shortest path in an **unweighted** graph.

---

## 4. ML Connection: Graph Neural Networks (GNNs)

A Graph Neural Network (GNN) extends deep learning to graph-structured data (like molecular molecules, citation networks, or social networks).
*   Under the hood, GNN layers perform **Message Passing**: each node aggregates features from its neighboring nodes (accessible via the adjacency list).
*   Understanding BFS and adjacency list representations is key to designing custom message-passing steps in GNN libraries like PyTorch Geometric.

---

## 📝 Practice Exercises

Open `lesson14_15_graphs.py` to write your solutions for Lessons 14 and 15:
1.  **DFS Traversal**: Implement Depth-First Search to return visited nodes list.
2.  **BFS Traversal**: Implement Breadth-First Search starting from a source node.
3.  **Detect Cycle in Undirected Graph**: Check if an undirected graph contains a cycle.
4.  **Number of Islands**: Given a 2D grid of '1's (land) and '0's (water), count the number of islands (a standard Google graph problem).
