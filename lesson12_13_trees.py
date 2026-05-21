# Lesson 12 & 13: Trees & BSTs Practice Problems
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==========================================
# Lesson 12: Binary Tree Traversals
# ==========================================

def inorder_traversal(root):
    """
    Returns the Inorder traversal of a binary tree (Left -> Root -> Right) as a list.
    
    Time Complexity: O(N)
    Space Complexity: O(N) due to recursion stack
    """
    # TODO: Implement your solution here
    pass


def level_order_traversal(root):
    """
    Returns the Level Order traversal (BFS) of a binary tree as a list of lists.
    Each sublist represents a level from top to bottom.
    
    Time Complexity: O(N)
    Space Complexity: O(N)
    """
    # TODO: Implement your solution here
    pass


def max_depth(root):
    """
    Given the root of a binary tree, return its maximum depth (height).
    
    Time Complexity: O(N)
    Space Complexity: O(N)
    """
    # TODO: Implement your solution here
    pass


# ==========================================
# Lesson 13: Binary Search Trees (BST)
# ==========================================

def search_bst(root, val):
    """
    Searches for 'val' in a BST.
    Returns the node containing 'val', or None if not found.
    
    Time Complexity: O(log N) average, O(N) worst case
    Space Complexity: O(log N) average, O(N) worst case
    """
    # TODO: Implement your solution here
    pass


def is_valid_bst(root):
    """
    Given the root of a binary tree, determine if it is a valid Binary Search Tree (BST).
    Use bounding values (min_val, max_val) to recursively validate subtrees.
    
    Time Complexity: O(N)
    Space Complexity: O(N)
    """
    # TODO: Implement your solution here
    pass


def lowest_common_ancestor(root, p, q):
    """
    Finds the Lowest Common Ancestor (LCA) node of two given nodes p and q in a BST.
    Note: Both p and q exist in the BST.
    
    Time Complexity: O(log N)
    Space Complexity: O(1) iterative or O(log N) recursive
    """
    # TODO: Implement your solution here
    pass


def kth_smallest(root, k):
    """
    Given the root of a BST and an integer k, return the k-th smallest element (1-indexed) in the BST.
    Hint: An inorder traversal of a BST visits nodes in sorted order!
    
    Time Complexity: O(N)
    Space Complexity: O(N)
    """
    # TODO: Implement your solution here
    pass


# Helper to build a simple tree for testing
#       3
#      / \
#     9  20
#       /  \
#      15   7
def build_test_tree():
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20, TreeNode(15), TreeNode(7))
    return root

# Helper to build a valid BST for testing
#       8
#      / \
#     3   10
#    / \    \
#   1   6   14
def build_test_bst():
    root = TreeNode(8)
    root.left = TreeNode(3, TreeNode(1), TreeNode(6))
    root.right = TreeNode(10, None, TreeNode(14))
    return root


if __name__ == "__main__":
    # Test cases to verify your solutions
    
    # 1. Inorder Traversal
    print("Testing inorder_traversal...")
    tree = build_test_tree()
    assert inorder_traversal(tree) == [9, 3, 15, 20, 7]
    print("inorder_traversal passed!")

    # 2. Level Order Traversal
    print("\nTesting level_order_traversal...")
    assert level_order_traversal(tree) == [[3], [9, 20], [15, 7]]
    print("level_order_traversal passed!")

    # 3. Max Depth
    print("\nTesting max_depth...")
    assert max_depth(tree) == 3
    assert max_depth(None) == 0
    print("max_depth passed!")

    # 4. Search BST
    print("\nTesting search_bst...")
    bst = build_test_bst()
    found = search_bst(bst, 6)
    assert found is not None and found.val == 6
    assert search_bst(bst, 99) is None
    print("search_bst passed!")

    # 5. Validate BST
    print("\nTesting is_valid_bst...")
    assert is_valid_bst(bst) is True
    # Invalidate by putting a larger value in the left subtree
    invalid_tree = TreeNode(5)
    invalid_tree.left = TreeNode(6)
    assert is_valid_bst(invalid_tree) is False
    print("is_valid_bst passed!")

    # 6. Lowest Common Ancestor
    print("\nTesting lowest_common_ancestor...")
    # LCA of 1 and 6 is 3
    lca_node = lowest_common_ancestor(bst, TreeNode(1), TreeNode(6))
    assert lca_node is not None and lca_node.val == 3
    # LCA of 3 and 10 is 8
    lca_node2 = lowest_common_ancestor(bst, TreeNode(3), TreeNode(10))
    assert lca_node2 is not None and lca_node2.val == 8
    print("lowest_common_ancestor passed!")

    # 7. Kth Smallest
    print("\nTesting kth_smallest...")
    # Sorted order of our BST: [1, 3, 6, 8, 10, 14]
    assert kth_smallest(bst, 1) == 1
    assert kth_smallest(bst, 3) == 6
    assert kth_smallest(bst, 5) == 10
    print("kth_smallest passed!")
    
    print("\nAll tests passed successfully!")
