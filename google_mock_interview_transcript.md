# Google MLE Mock Interview Transcript: Course Schedule II

This transcript illustrates a real, high-fidelity Google MLE coding round. It shows how the candidate communicates their thoughts, handles trade-offs, and validates code.

*   **Interviewer (I)**: Software Engineer at Google
*   **Candidate (C)**: Machine Learning Engineer applicant

---

## Phase 1: Clarification & Bounds

**[I]**: Let's start. Here is the question: There are a total of `numCourses` courses you have to take, labeled from `0` to `numCourses - 1`. Some courses may have prerequisites. For example, to take course `0`, you must first take course `1`, represented as a pair: `[0, 1]`. Given the total number of courses and a list of prerequisite pairs, return the ordering of courses you should take to finish all courses. If there are multiple valid answers, return any of them. If it is impossible, return an empty array.

**[C]**: Thank you. Let me repeat my understanding. If we have $N$ courses, we want to find a linear order to take them satisfying all dependency constraints. For example, if prerequisites are `[[0, 1]]`, I must take `1` before `0`. So a valid order is `[1, 0]`. Is that correct?

**[I]**: Yes, that is correct.

**[C]**: Great. Let me clarify a few parameters:
1.  Can there be duplicate dependencies in the input, like `[0, 1]` appearing twice?
2.  What is the scale of `numCourses`? Can it be up to $10^5$?
3.  Are there any disconnected courses—courses that have no prerequisites and are not prerequisites for other courses?

**[I]**: Good questions. Yes, there can be duplicate dependencies, you should handle them. `numCourses` can be up to $10^5$, and the number of prerequisite edges can be up to $10^5$. Yes, there can be isolated courses; you should include them in the final output in any valid position.

**[C]**: Okay. Because we have dependencies between courses, I can model this problem as a **Directed Graph**. Each course is a vertex. A dependency `[0, 1]` means there is a directed edge from `1` (prereq) to `0` (course). To find the correct ordering, we need to perform a **Topological Sort** on this graph.

---

## Phase 2: Algorithmic Design & Trade-offs

**[C]**: There are two standard algorithms for Topological Sort:
1.  **DFS-based Topological Sort**: We traverse the graph using DFS and push nodes onto a stack when they have no more outgoing edges, then reverse the stack.
2.  **Kahn's Algorithm (BFS-based)**: We track the "in-degree" (number of incoming dependencies) of each node. We start with nodes that have in-degree 0 (no prerequisites) and put them in a queue. We process them level-by-level, reducing the in-degrees of their neighbors.

**[I]**: Which one would you prefer here, and why?

**[C]**: I prefer **Kahn's Algorithm**. 
*   *Cycle Detection*: It detects cycles naturally. If our final sorted list contains fewer nodes than `numCourses`, it means there is a cycle (deadlock), and we can return `[]`. In DFS, we have to maintain a recursion state set (like a gray/black node tracking system) to detect cycles, which is slightly more error-prone to write during a timed interview.
*   *Memory*: Kahn's uses a queue iteratively, avoiding recursion. For $10^5$ nodes, recursive DFS could trigger stack overflow depending on the call stack depth limit.

**[I]**: Excellent. What is the time and space complexity of Kahn's Algorithm?

**[C]**: 
*   **Time Complexity**: $O(V + E)$ where $V = \text{numCourses}$ and $E = \text{prerequisites}$. We visit each vertex once and decrement each edge once.
*   **Space Complexity**: $O(V + E)$ to build the adjacency list, plus $O(V)$ for the in-degree array and BFS queue. This is optimal.

**[I]**: Great. Please write the code.

---

## Phase 3: Coding

**[C]**: I will write the code in Python. I'll make sure to build the adjacency list and the in-degree array.

*(Candidate types the code while explaining the logic line-by-line)*

```python
from collections import deque

def find_order(num_courses, prerequisites):
    # 1. Build the adjacency list and in-degree array
    adj_list = {i: [] for i in range(num_courses)}
    in_degree = [0] * num_courses
    
    for course, prereq in prerequisites:
        adj_list[prereq].append(course)
        in_degree[course] += 1
        
    # 2. Enqueue all nodes with in-degree 0
    queue = deque([i for i in range(num_courses) if in_degree[i] == 0])
    order = []
    
    # 3. BFS processing
    while queue:
        curr = queue.popleft()
        order.append(curr)
        
        for neighbor in adj_list[curr]:
            in_degree[neighbor] -= 1
            # If all prerequisites are cleared, we can take this course
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
                
    # 4. If we successfully sorted all courses, return order. Else, a cycle exists.
    if len(order) == num_courses:
        return order
    return []
```

---

## Phase 4: Dry Run & Testing

**[C]**: The code is complete. Let me walk through a test case to verify its correctness.
Suppose we have:
*   `num_courses = 4`
*   `prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]`

Let's build the graph state:
*   `adj_list`:
    *   `0 -> [1, 2]`
    *   `1 -> [3]`
    *   `2 -> [3]`
    *   `3 -> []`
*   `in_degree`:
    *   Course 0: `0` (no incoming edges)
    *   Course 1: `1` (from 0)
    *   Course 2: `1` (from 0)
    *   Course 3: `2` (from 1 and 2)

Now let's trace the execution:
1.  Initialize queue: `queue = deque([0])` (since 0 is the only node with in-degree 0). `order = []`.
2.  **Iter 1**:
    *   Pop `curr = 0`. `order = [0]`.
    *   Neighbors of 0 are 1 and 2.
    *   Decrement `in_degree[1]` to 0. Enqueue 1. `queue = deque([1])`.
    *   Decrement `in_degree[2]` to 0. Enqueue 2. `queue = deque([1, 2])`.
3.  **Iter 2**:
    *   Pop `curr = 1`. `order = [0, 1]`.
    *   Neighbors of 1 is 3.
    *   Decrement `in_degree[3]` to 1. (Does not enqueue since in-degree > 0).
4.  **Iter 3**:
    *   Pop `curr = 2`. `order = [0, 1, 2]`.
    *   Neighbors of 2 is 3.
    *   Decrement `in_degree[3]` to 0. Enqueue 3. `queue = deque([3])`.
5.  **Iter 4**:
    *   Pop `curr = 3`. `order = [0, 1, 2, 3]`.
    *   No neighbors for 3. Queue is now empty.
6.  End check: `len(order)` is 4, which equals `num_courses` (4).
7.  Returns `[0, 1, 2, 3]`, which is indeed a valid schedule.

Let's check an edge case: **a cycle**.
*   `num_courses = 2`
*   `prerequisites = [[1, 0], [0, 1]]`
*   `in_degree` will be `[1, 1]`.
*   Queue initializes to `[]` because no node has in-degree 0.
*   Loop doesn't run. `order = []`.
*   `len(order)` is 0 != `num_courses` (2).
*   Returns `[]`. Correct!

**[I]**: Outstanding. The code is clean, well-tested, and optimized. Let's move on to the systems round.
