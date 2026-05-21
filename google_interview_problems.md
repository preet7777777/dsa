# Google MLE Interview Problems: Curated Problem Bank

This file contains actual, high-frequency Google coding interview questions (Medium/Hard) across all major DSA topics. Each problem includes the logic, Python code, and complexity analysis.

---

## 🗺️ Problem Index

1.  **Arrays/Hashing**: [Two Sum](#1-two-sum-easy-to-medium-optimization)
2.  **Sliding Window**: [Longest Substring Without Repeating Characters](#2-longest-substring-without-repeating-characters-medium)
3.  **Heaps**: [Kth Largest Element in an Array](#3-kth-largest-element-in-an-array-medium)
4.  **Trees**: [Validate Binary Search Tree](#4-validate-binary-search-tree-medium)
5.  **Trees**: [Lowest Common Ancestor (LCA)](#5-lowest-common-ancestor-of-a-binary-tree-medium)
6.  **Graphs**: [Number of Islands](#6-number-of-islands-medium)
7.  **Graphs**: [Course Schedule II (Topological Sort)](#7-course-schedule-ii-topological-sort-medium)
8.  **Graphs**: [Network Delay Time (Dijkstra)](#8-network-delay-time-dijkstra-medium)
9.  **Graphs/Union-Find**: [Evaluate Division](#9-evaluate-division-medium-to-hard)

---

## 1. Two Sum (Easy to Medium Optimization)
**Problem**: Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`.

### Logic
*   *Naive ($O(N^2)$)*: Nested loops checking every pair.
*   *Optimal ($O(N)$)*: Scan the array from left to right. For each number `x`, search if its complement `target - x` has already been seen. We store seen numbers and their indices in a hash map for $O(1)$ lookups.

### Python Code
```python
def two_sum(nums, target):
    seen = {} # val -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```
*   **Time Complexity**: $O(N)$ - single pass through the array.
*   **Space Complexity**: $O(N)$ - to store at most $N$ elements in the dictionary.

---

## 2. Longest Substring Without Repeating Characters (Medium)
**Problem**: Given a string `s`, find the length of the longest substring without repeating characters.

### Logic
*   *Optimal ($O(N)$)*: Use a **dynamic Sliding Window** defined by two pointers: `left` and `right`.
*   As we move `right` to expand the window, we add the character to a set.
*   If we encounter a duplicate character, we shrink the window by moving `left` forward until the duplicate character is removed from the window.

### Python Code
```python
def length_of_longest_substring(s):
    char_set = set()
    left = 0
    max_len = 0
    
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_len = max(max_len, right - left + 1)
        
    return max_len
```
*   **Time Complexity**: $O(N)$ - each character is visited at most twice (once by `right`, once by `left`).
*   **Space Complexity**: $O(\min(M, N))$ - size of the set where $M$ is the alphabet size.

---

## 3. Kth Largest Element in an Array (Medium)
**Problem**: Given an unsorted integer array `nums` and an integer `k`, return the `k`-th largest element in the array.

### Logic
*   *Sort ($O(N \log N)$)*: Sort the array and return `nums[-k]`.
*   *Min-Heap ($O(N \log K)$)*: Maintain a Min-Heap of size $K$. 
    *   Iterate through elements. Push to heap.
    *   If heap size exceeds $K$, pop the smallest element.
    *   At the end, the root of the heap is the $K$-th largest element.

### Python Code
```python
import heapq

def find_kth_largest(nums, k):
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
```
*   **Time Complexity**: $O(N \log K)$ - maintaining a heap of size $K$.
*   **Space Complexity**: $O(K)$ - auxiliary storage for the heap.

---

## 4. Validate Binary Search Tree (Medium)
**Problem**: Given the root of a binary tree, determine if it is a valid Binary Search Tree (BST).

### Logic
*   A binary tree node is valid if its value lies within a valid range `(low, high)`.
*   The Root's range is `(-inf, inf)`.
*   When traversing to the left child, the upper boundary changes: `(low, root.val)`.
*   When traversing to the right child, the lower boundary changes: `(root.val, high)`.

### Python Code
```python
def is_valid_bst(root):
    def validate(node, low, high):
        if not node:
            return True
        if not (low < node.val < high):
            return False
        return validate(node.left, low, node.val) and validate(node.right, node.val, high)
        
    return validate(root, float('-inf'), float('inf'))
```
*   **Time Complexity**: $O(N)$ - we visit each node exactly once.
*   **Space Complexity**: $O(N)$ - recursive call stack depth in the worst case (skewed tree).

---

## 5. Lowest Common Ancestor of a Binary Tree (Medium)
**Problem**: Given a binary tree, find the lowest common ancestor (LCA) of two given nodes `p` and `q`.

### Logic
*   Recursively search left and right subtrees.
*   If a subtree contains either `p` or `q`, return that node.
*   If both left and right recursive searches return a non-null node, it means `p` is in one subtree and `q` is in the other. Thus, the current node is their LCA.
*   Otherwise, return whichever search returned a non-null node.

### Python Code
```python
def lowest_common_ancestor(root, p, q):
    if not root or root == p or root == q:
        return root
        
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    
    if left and right:
        return root # This node is the split point (LCA)
    return left if left else right
```
*   **Time Complexity**: $O(N)$ - visits every node.
*   **Space Complexity**: $O(N)$ - recursion call stack.

---

## 6. Number of Islands (Medium)
**Problem**: Given an $M \times N$ 2D grid representing a map of '1's (land) and '0's (water), return the number of islands.

### Logic
*   Iterate through the grid. When we find land (`'1'`), we increment our island count and trigger a DFS (or BFS) traversal.
*   The DFS visits all adjacent land cells (up, down, left, right) and marks them as visited (e.g. by changing `'1'` to `'0'`) to avoid recounting.

### Python Code
```python
def num_islands(grid):
    if not grid:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    count = 0
    
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
            return
        grid[r][c] = '0' # Mark as visited
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                dfs(r, c)
                
    return count
```
*   **Time Complexity**: $O(M \times N)$ - where $M$ is rows and $N$ is columns.
*   **Space Complexity**: $O(M \times N)$ - recursion stack depth if the entire grid is land.

---

## 7. Course Schedule II (Topological Sort) (Medium)
**Problem**: There are a total of `numCourses` courses labeled from `0` to `numCourses - 1`. You are given prerequisites where `prerequisites[i] = [ai, bi]` indicates that you must take course `bi` before `ai`. Return the ordering of courses you should take to finish all courses. If impossible, return an empty list.

### Logic
*   This is a cycle detection and linear ordering problem on a Directed Graph.
*   Use **Kahn's Algorithm** (in-degree BFS):
    1.  Build an adjacency list and calculate the in-degree of all nodes.
    2.  Add all nodes with in-degree 0 (no dependencies) to a queue.
    3.  Pop from queue, add to topological order, decrement neighbors' in-degree.
    4.  If a neighbor's in-degree drops to 0, enqueue it.
    5.  If order length equals `numCourses`, return the order; else, there is a cycle.

### Python Code
```python
from collections import deque

def find_order(numCourses, prerequisites):
    adj = {i: [] for i in range(numCourses)}
    in_degree = [0] * numCourses
    
    for course, prereq in prerequisites:
        adj[prereq].append(course)
        in_degree[course] += 1
        
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    order = []
    
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in adj[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
                
    return order if len(order) == numCourses else []
```
*   **Time Complexity**: $O(V + E)$ - where $V = \text{numCourses}$ and $E = \text{len(prerequisites)}$.
*   **Space Complexity**: $O(V + E)$ - to store graph structure.

---

## 8. Network Delay Time (Dijkstra) (Medium)
**Problem**: You are given a network of `n` nodes labeled from 1 to `n`. You are also given `times`, a list of directed travel times where `times[i] = (ui, vi, wi)`. We send a signal from a given node `k`. Return the minimum time it takes for all nodes to receive the signal. If impossible, return -1.

### Logic
*   This is a Single-Source Shortest Path problem on a weighted graph with positive weights. Use **Dijkstra's Algorithm**.
*   We use a min-heap to always visit the unvisited node with the shortest known path.
*   Once a node is visited, its distance is finalized. The final answer is the maximum distance among all nodes (since the signal travels in parallel).

### Python Code
```python
import heapq

def network_delay_time(times, n, k):
    adj = {i: [] for i in range(1, n + 1)}
    for u, v, w in times:
        adj[u].append((v, w))
        
    min_heap = [(0, k)] # (distance, node)
    visited = set()
    dist = {}
    
    while min_heap:
        d, node = heapq.heappop(min_heap)
        if node in visited:
            continue
        visited.add(node)
        dist[node] = d
        
        for neighbor, weight in adj[node]:
            if neighbor not in visited:
                heapq.heappush(min_heap, (d + weight, neighbor))
                
    return max(dist.values()) if len(visited) == n else -1
```
*   **Time Complexity**: $O(E \log V)$ - heap operations dominate.
*   **Space Complexity**: $O(V + E)$ - storage for graph adjacency lists.

---

## 9. Evaluate Division (Medium to Hard)
**Problem**: You are given equations of the form `A / B = k`. Given queries, find the answer for division queries (e.g., `A / C = ?`). Return -1.0 if not defined.

### Logic
*   Represent the divisions as a **directed weighted graph**:
    *   An equation `A / B = 2.0` represents a directed edge from `A -> B` with weight `2.0`, and a reverse edge `B -> A` with weight `1 / 2.0 = 0.5`.
*   To answer query `X / Y`, perform a path search (DFS) from `X` to `Y`.
*   Multiply edge weights along the path to find the result.

### Python Code
```python
def calc_equation(equations, values, queries):
    adj = {}
    for (x, y), val in zip(equations, values):
        if x not in adj: adj[x] = []
        if y not in adj: adj[y] = []
        adj[x].append((y, val))
        adj[y].append((x, 1.0 / val))
        
    def dfs(src, dst, visited):
        if src not in adj or dst not in adj:
            return -1.0
        if src == dst:
            return 1.0
        visited.add(src)
        for neighbor, weight in adj[src]:
            if neighbor not in visited:
                val = dfs(neighbor, dst, visited)
                if val != -1.0:
                    return weight * val
        return -1.0

    output = []
    for x, y in queries:
        output.append(dfs(x, y, set()))
    return output
```
*   **Time Complexity**: $O(Q \times (V + E))$ - where $Q$ is queries, $V$ equations variables, $E$ equations.
*   **Space Complexity**: $O(V + E)$ - graph storage.
