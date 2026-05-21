# Lesson 12 & 13 Solutions: Trees & BSTs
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
    res = []
    def traverse(node):
        if not node:
            return
        traverse(node.left)
        res.append(node.val)
        traverse(node.right)
    traverse(root)
    return res


def level_order_traversal(root):
    if not root:
        return []
    res = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        level_nodes = []
        for _ in range(level_size):
            curr = queue.popleft()
            level_nodes.append(curr.val)
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)
        res.append(level_nodes)
    return res


def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


# ==========================================
# Lesson 13: Binary Search Trees (BST)
# ==========================================

def search_bst(root, val):
    curr = root
    while curr:
        if curr.val == val:
            return curr
        elif val < curr.val:
            curr = curr.left
        else:
            curr = curr.right
    return None


def is_valid_bst(root):
    def validate(node, low, high):
        if not node:
            return True
        if not (low < node.val < high):
            return False
        return validate(node.left, low, node.val) and validate(node.right, node.val, high)
        
    return validate(root, float('-inf'), float('inf'))


def lowest_common_ancestor(root, p, q):
    curr = root
    while curr:
        if p.val < curr.val and q.val < curr.val:
            curr = curr.left
        elif p.val > curr.val and q.val > curr.val:
            curr = curr.right
        else:
            return curr
    return None


def kth_smallest(root, k):
    # Inorder traversal yields sorted elements; collect them and return index k-1
    res = []
    def inorder(node):
        if not node or len(res) >= k:
            return
        inorder(node.left)
        res.append(node.val)
        inorder(node.right)
    inorder(root)
    return res[k - 1]


def build_test_tree():
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20, TreeNode(15), TreeNode(7))
    return root

def build_test_bst():
    root = TreeNode(8)
    root.left = TreeNode(3, TreeNode(1), TreeNode(6))
    root.right = TreeNode(10, None, TreeNode(14))
    return root


if __name__ == "__main__":
    # Test assertions
    print("Testing inorder_traversal...")
    tree = build_test_tree()
    assert inorder_traversal(tree) == [9, 3, 15, 20, 7]
    print("inorder_traversal passed!")

    print("\nTesting level_order_traversal...")
    assert level_order_traversal(tree) == [[3], [9, 20], [15, 7]]
    print("level_order_traversal passed!")

    print("\nTesting max_depth...")
    assert max_depth(tree) == 3
    assert max_depth(None) == 0
    print("max_depth passed!")

    print("\nTesting search_bst...")
    bst = build_test_bst()
    found = search_bst(bst, 6)
    assert found is not None and found.val == 6
    assert search_bst(bst, 99) is None
    print("search_bst passed!")

    print("\nTesting is_valid_bst...")
    assert is_valid_bst(bst) is True
    invalid_tree = TreeNode(5)
    invalid_tree.left = TreeNode(6)
    assert is_valid_bst(invalid_tree) is False
    print("is_valid_bst passed!")

    print("\nTesting lowest_common_ancestor...")
    lca_node = lowest_common_ancestor(bst, TreeNode(1), TreeNode(6))
    assert lca_node is not None and lca_node.val == 3
    lca_node2 = lowest_common_ancestor(bst, TreeNode(3), TreeNode(10))
    assert lca_node2 is not None and lca_node2.val == 8
    print("lowest_common_ancestor passed!")

    print("\nTesting kth_smallest...")
    assert kth_smallest(bst, 1) == 1
    assert kth_smallest(bst, 3) == 6
    assert kth_smallest(bst, 5) == 10
    print("kth_smallest passed!")
    
    print("\nAll tests passed successfully!")
