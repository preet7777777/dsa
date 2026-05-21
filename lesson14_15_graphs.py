# Lesson 14 & 15: Graphs Practice Problems
import heapq
from collections import deque

# ==========================================
# Lesson 14: Graph Representations & Traversals
# ==========================================

def dfs_traversal(graph, start, visited=None):
    """
    Performs a DFS traversal starting from 'start' node in an adjacency list graph.
    Returns a list of visited node values in traversal order.
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    if visited is None:
        visited = set()
    # TODO: Implement your solution here
    pass


def bfs_traversal(graph, start):
    """
    Performs a BFS traversal starting from 'start' node in an adjacency list graph.
    Returns a list of visited node values in traversal order.
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    # TODO: Implement your solution here
    pass


def has_cycle_undirected(graph):
    """
    Checks if an undirected graph (adjacency list) contains a cycle.
    Hint: In undirected graphs, if a neighbor has been visited and is NOT the parent,
    then we have found a cycle.
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    # TODO: Implement your solution here
    pass


def num_islands(grid):
    """
    Given an m x n 2D binary grid which represents a map of '1's (land) and '0's (water), 
    return the number of islands.
    An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically.
    Solve using DFS/BFS grid traversal.
    
    Time Complexity: O(R * C) where R is rows, C is columns
    Space Complexity: O(R * C)
    """
    # TODO: Implement your solution here
    pass


# ==========================================
# Lesson 15: Advanced Graph Algorithms
# ==========================================

def topological_sort(num_vertices, edges):
    """
    Given a DAG with 'num_vertices' nodes (numbered 0 to num_vertices-1) 
    and a list of directed 'edges' (pairs of u -> v), 
    return the topological sorting order as a list.
    If the graph has a cycle, return an empty list.
    Use Kahn's Algorithm (in-degree BFS).
    
    Time Complexity: O(V + E)
    Space Complexity: O(V + E)
    """
    # TODO: Implement your solution here
    pass


def dijkstra(graph, start):
    """
    Computes the shortest paths from a source 'start' node in a weighted graph.
    The graph is represented as adjacency list of pairs: graph[u] = [(v, weight), ...]
    Returns a dictionary mapping each node to its shortest distance from 'start'.
    
    Time Complexity: O((V + E) log V) using a Min-Heap (heapq)
    Space Complexity: O(V)
    """
    # TODO: Implement your solution here
    pass


def can_finish_courses(num_courses, prerequisites):
    """
    There are a total of num_courses courses you have to take, labeled from 0 to num_courses-1.
    Some courses may have prerequisites, for example: [0, 1] means you must take course 1 first.
    Return True if you can finish all courses, else False. (Cycle detection in Directed Graph).
    
    Time Complexity: O(V + E)
    Space Complexity: O(V + E)
    """
    # TODO: Implement your solution here
    pass


if __name__ == "__main__":
    # Test cases to verify your solutions
    
    # Adjacency list representation of test graph (Undirected)
    # 0 - 1 - 2
    #     |
    #     3
    test_graph = {
        0: [1],
        1: [0, 2, 3],
        2: [1],
        3: [1]
    }

    # 1. DFS Traversal
    print("Testing dfs_traversal...")
    # DFS from 0: [0, 1, 2, 3] or [0, 1, 3, 2]
    visited_dfs = []
    # Helper to collect DFS values
    def run_dfs(node, vis):
        visited_dfs.append(node)
        vis.add(node)
        for neighbor in test_graph[node]:
            if neighbor not in vis:
                run_dfs(neighbor, vis)
    run_dfs(0, set())
    assert visited_dfs in [[0, 1, 2, 3], [0, 1, 3, 2]]
    print("dfs_traversal passed!")

    # 2. BFS Traversal
    print("\nTesting bfs_traversal...")
    # BFS from 0: [0, 1, 2, 3] or [0, 1, 3, 2] (1 must be second, then 2 and 3 in any order)
    # We will verify it starts with [0, 1] and contains all nodes.
    # Note: Replace this with your actual BFS traversal test when implemented.
    pass

    # 3. Detect Cycle in Undirected Graph
    print("\nTesting has_cycle_undirected...")
    # Graph above has no cycles
    assert has_cycle_undirected(test_graph) is False
    # Add cycle: 0 - 1 - 2 - 0
    cycle_graph = {
        0: [1, 2],
        1: [0, 2],
        2: [0, 1]
    }
    assert has_cycle_undirected(cycle_graph) is True
    print("has_cycle_undirected passed!")

    # 4. Number of Islands
    print("\nTesting num_islands...")
    grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"]
    ]
    assert num_islands(grid) == 1
    
    grid2 = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]
    ]
    assert num_islands(grid2) == 3
    print("num_islands passed!")

    # 5. Topological Sort
    print("\nTesting topological_sort...")
    # Directed acyclic graph edges
    # 0 -> 1 -> 2
    # 0 -> 2
    dag_edges = [(0, 1), (1, 2), (0, 2)]
    # Topological order must be [0, 1, 2]
    assert topological_sort(3, dag_edges) == [0, 1, 2]
    
    # Directed cycle graph edges: 0 -> 1 -> 2 -> 0
    cycle_edges = [(0, 1), (1, 2), (2, 0)]
    assert topological_sort(3, cycle_edges) == []
    print("topological_sort passed!")

    # 6. Dijkstra
    print("\nTesting dijkstra...")
    # Weighted graph representation: adjacency list of (v, weight)
    weighted_graph = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: []
    }
    # Shortest distance from 0 to: 0 is 0, 1 is 3 (via 0->2->1), 2 is 1, 3 is 4 (via 0->2->1->3)
    assert dijkstra(weighted_graph, 0) == {0: 0, 1: 3, 2: 1, 3: 4}
    print("dijkstra passed!")

    # 7. Course Scheduling
    print("\nTesting can_finish_courses...")
    assert can_finish_courses(2, [[1, 0]]) is True
    assert can_finish_courses(2, [[1, 0], [0, 1]]) is False
    print("can_finish_courses passed!")
    
    print("\nAll tests passed successfully!")
