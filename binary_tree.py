"""
BinaryTree class with traversal algorithms
Students need to implement: in_order(), pre_order(), post_order()
"""

from binary_tree_node import BinaryTreeNode

class BinaryTree:
    def __init__(self, root=None):
        """Initialize binary tree with root node"""
        self.root = root
    
    def in_order(self, node=None):
        """
        In-order traversal: Left -> Root -> Right
        
        TODO: Implement in-order traversal
        Algorithm:
        1. If node is None, set it to self.root
        2. If node is still None, return
        3. Recursively traverse left subtree
        4. Print/visit current node's data
        5. Recursively traverse right subtree
        """
        if node is None:
            node=self.root
        if node is None:
            return
        
        if node.left :
            self.in_order(node.left)
        print(node.data, end=" ")
        if node.right :
            self.in_order(node.right)
        
    
    def pre_order(self, node=None):
        """
        Pre-order traversal: Root -> Left -> Right
        
        TODO: Implement pre-order traversal
        Algorithm:
        1. If node is None, set it to self.root
        2. If node is still None, return
        3. Print/visit current node's data
        4. Recursively traverse left subtree
        5. Recursively traverse right subtree
        """
        if node is None:
            node=self.root
        if node is None:
            return
        
        print(node.data, end=" ")
        if node.left :
            self.pre_order(node.left)
        if node.right :
            self.pre_order(node.right)
    
    def post_order(self, node=None):
        """
        Post-order traversal: Left -> Right -> Root
        
        TODO: Implement post-order traversal
        Algorithm:
        1. If node is None, set it to self.root
        2. If node is still None, return
        3. Recursively traverse left subtree
        4. Recursively traverse right subtree
        5. Print/visit current node's data
        """
        if node is None:
            node=self.root
        if node is None:
            return
        
        if node.left :
            self.post_order(node.left)
        if node.right :
            self.post_order(node.right)
        print(node.data, end=" ")
    
    # TREE METRICS - ALREADY IMPLEMENTED
    def height(self, node=None):
        """Calculate tree height - ALREADY IMPLEMENTED"""
        if node is None:
            node = self.root
        if node is None:
            return 0
        
        left_height = self.height(node.left)
        right_height = self.height(node.right)
        return 1 + max(left_height, right_height)
    
    def count_nodes(self, node=None):
        """Count total nodes - ALREADY IMPLEMENTED"""
        if node is None:
            node = self.root
        if node is None:
            return 0
        
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)
    
    def count_leaves(self, node=None):
        """Count leaf nodes - ALREADY IMPLEMENTED"""
        if node is None:
            node = self.root
        if node is None:
            return 0
        
        if node.left is None and node.right is None:
            return 1
        
        return self.count_leaves(node.left) + self.count_leaves(node.right)


# Test code
if __name__ == "__main__":
    print("Testing BinaryTree traversals...")
    
    # Create test tree:
    #       A
    #      / \
    #     B   C
    #    / \   \
    #   D   E   F
    
    root = BinaryTreeNode('A')
    root.left = BinaryTreeNode('B')
    root.right = BinaryTreeNode('C')
    root.left.left = BinaryTreeNode('D')
    root.left.right = BinaryTreeNode('E')
    root.right.right = BinaryTreeNode('F')
    
    tree = BinaryTree(root)
    
    print("\nIn-order (expected: D B E A C F): ", end="")
    tree.in_order()
    
    print("\nPre-order (expected: A B D E C F): ", end="")
    tree.pre_order()
    
    print("\nPost-order (expected: D E B F C A): ", end="")
    tree.post_order()
    
    print(f"\n\nHeight: {tree.height()} (expected: 3)")
    print(f"Total nodes: {tree.count_nodes()} (expected: 6)")
    print(f"Leaf nodes: {tree.count_leaves()} (expected: 3)")
