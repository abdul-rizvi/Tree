"""
BinaryTreeNode class for binary tree implementation
Students need to implement: Full class initialization
"""

class BinaryTreeNode:
    def __init__(self, data):
        """
        Initialize a binary tree node.
        
        Args:
            data: The data to store in this node (must be comparable for BST)
        """
        self.data = data
        self.left = None   # Left child
        self.right = None  # Right child


# Test code
if __name__ == "__main__":
    print("Testing BinaryTreeNode...")
    
    # Create nodes
    root = BinaryTreeNode(50)
    root.left = BinaryTreeNode(30)
    root.right = BinaryTreeNode(70)
    root.left.left = BinaryTreeNode(20)
    root.left.right = BinaryTreeNode(40)
    
    print(f"Root: {root.data}")
    print(f"Left child: {root.left.data}")
    print(f"Right child: {root.right.data}")
    print(f"Left-left child: {root.left.left.data}")
    print(f"Left-right child: {root.left.right.data}")
