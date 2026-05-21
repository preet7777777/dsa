# Lesson 14 & 15 Solutions: Graphs
import heapq
from collections import deque

# ==========================================
# Lesson 14: Graph Representations & Traversals
# ==========================================

def dfs_traversal(graph, start, visited=None):
    if visited is None:
        visited = set()
    res = []
    def dfs(node):
        visited.add(node)
        res.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                dfs(neighbor)
    dfs(start)
    return res


def bfs_traversal(graph, start):
    visited = set([start])
    queue = deque([start])
    res = []
    while queue:
        node = queue.popleft()
        res.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return res


def has_cycle_undirected(graph):
    visited = set()
    
    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False
        
    for node in graph:
        if node not in visited:
            if dfs(node, -1):
                return True
    return False


def num_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0
    
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
            return
        grid[r][c] = '0'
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


# ==========================================
# Lesson 15: Advanced Graph Algorithms
# ==========================================

def topological_sort(num_vertices, edges):
    adj = {i: [] for i in range(num_vertices)}
    in_degree = [0] * num_vertices
    
    for u, v in edges:
        adj[u].append(v)
        in_degree[v] += 1
        
    queue = deque([i for i in range(num_vertices) if in_degree[i] == 0])
    order = []
    
    while queue:
        curr = queue.popleft()
        order.append(curr)
        for neighbor in adj[curr]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
                
    return order if len(order) == num_vertices else []


def dijkstra(graph, start):
    min_heap = [(0, start)] # (distance, node)
    distances = {start: 0}
    visited = set()
    
    while min_heap:
        dist, curr = heapq.heappop(min_heap)
        if curr in visited:
            continue
        visited.add(curr)
        
        for neighbor, weight in graph.get(curr, []):
            if neighbor not in visited:
                old_dist = distances.get(neighbor, float('inf'))
                new_dist = dist + weight
                if new_dist < old_dist:
                    distances[neighbor] = new_dist
                    heapq.heappush(min_heap, (new_dist, neighbor))
                    
    # Ensure all reachable vertices are included (unreachable remain omitted or infinity)
    return distances


def can_finish_courses(num_courses, prerequisites):
    adj = {i: [] for i in range(num_courses)}
    in_degree = [0] * num_courses
    for course, prereq in prerequisites:
        adj[prereq].append(course)
        in_degree[course] += 1
        
    queue = deque([i for i in range(num_courses) if in_degree[i] == 0])
    count = 0
    while queue:
        curr = queue.popleft()
        count += 1
        for neighbor in adj[curr]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
                
    return count == num_courses


if __name__ == "__main__":
    # Test assertions
    test_graph = {
        0: [1],
        1: [0, 2, 3],
        2: [1],
        3: [1]
    }

    print("Testing dfs_traversal...")
    assert dfs_traversal(test_graph, 0) in [[0, 1, 2, 3], [0, 1, 3, 2]]
    print("dfs_traversal passed!")

    print("\nTesting bfs_traversal...")
    assert bfs_traversal(test_graph, 0) in [[0, 1, 2, 3], [0, 1, 3, 2]]
    print("bfs_traversal passed!")

    print("\nTesting has_cycle_undirected...")
    assert has_cycle_undirected(test_graph) is False
    cycle_graph = {
        0: [1, 2],
        1: [0, 2],
        2: [0, 1]
    }
    assert has_cycle_undirected(cycle_graph) is True
    print("has_cycle_undirected passed!")

    print("\nTesting num_islands...")
    grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"]
    ]
    assert num_islands(grid) == 1
    print("num_islands passed!")

    print("\nTesting topological_sort...")
    dag_edges = [(0, 1), (1, 2), (0, 2)]
    assert topological_sort(3, dag_edges) == [0, 1, 2]
    cycle_edges = [(0, 1), (1, 2), (2, 0)]
    assert topological_sort(3, cycle_edges) == []
    print("topological_sort passed!")

    print("\nTesting dijkstra...")
    weighted_graph = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: []
    }
    assert dijkstra(weighted_graph, 0) == {0: 0, 1: 3, 2: 1, 3: 4}
    print("dijkstra passed!")

    print("\nTesting can_finish_courses...")
    assert can_finish_courses(2, [[1, 0]]) is True
    assert can_finish_courses(2, [[1, 0], [0, 1]]) is False
    print("can_finish_courses passed!")
    
    print("\nAll tests passed successfully!")
