"""
Binary Search Tree implementation
Students need to implement: 
- _insert_recursive()
- _search_recursive() and search_iterative()
- _delete_recursive() and _find_min()
"""

from binary_tree_node import BinaryTreeNode

class BinarySearchTree:
    def __init__(self):
        """Initialize empty BST"""
        self.root = None
    
    # ========== INSERT OPERATIONS ==========
    
    def insert(self, data):
        """Public insert method using recursive implementation"""
        self.root = self._insert_recursive(self.root, data)
    
    def _insert_recursive(self, node, data):
        """
        Recursive helper to insert data into BST
        
        TODO: Implement recursive insert
        Algorithm:
        1. If node is None, return a new BinaryTreeNode with data
        2. If data < node.data:
           - Recursively insert into left subtree
           - Set node.left to the result
        3. Else if data > node.data:
           - Recursively insert into right subtree
           - Set node.right to the result
        4. Return node (ignore duplicates)
        """
        if node is None:
            return BinaryTreeNode(data)
       
        if data < node.data: 
            node.left=self._insert_recursive(node.left,data)
        
        elif data > node.data: 
            node.right=self._insert_recursive(node.right,data)

        return node
    
    def insert_iterative(self, data):
        """Iterative insert - ALREADY IMPLEMENTED"""
        if self.root is None:
            self.root = BinaryTreeNode(data)
            return
        
        current = self.root
        while True:
            if data < current.data:
                if current.left is None:
                    current.left = BinaryTreeNode(data)
                    return
                current = current.left
            elif data > current.data:
                if current.right is None:
                    current.right = BinaryTreeNode(data)
                    return
                current = current.right
            else:
                return  # Duplicate, ignore
    
    # ========== SEARCH OPERATIONS ==========
    
    def search(self, data):
        """Public search method using recursive implementation"""
        return self._search_recursive(self.root, data)
    
    def _search_recursive(self, node, data):
        """
        Recursive helper to search for data
        
        TODO: Implement recursive search
        Algorithm:
        1. Base case: if node is None, return False (not found)
        2. Base case: if data == node.data, return True (found)
        3. Recursive case: if data < node.data
           - Recursively search left subtree
        4. Recursive case: if data > node.data
           - Recursively search right subtree
        """
        if node is None:
            return False
        if node.data== data:
            return True
        if data<node.data:
            return self._search_recursive(node.left,data)
        else:
            return self._search_recursive(node.right,data)
    
    def search_iterative(self, data):
        """
        Iterative search implementation
        
        TODO: Implement iterative search
        Algorithm:
        1. Start with current = self.root
        2. While current is not None:
           - If data == current.data, return True
           - Else if data < current.data, move to left child
           - Else move to right child
        3. If we exit loop, return False (not found)
        """
        node=self.root

        if node is None:
            return False
        if node.data== data:
            return True
        
        while node:
            if node.data== data:
                return True
            if data<node.data:
                node=node.left
            else:
                node=node.right
    
        
        return False
    
    # ========== DELETE OPERATIONS ==========
    
    def delete(self, data):
        """Public delete method"""
        self.root = self._delete_recursive(self.root, data)
    
    def _delete_recursive(self, node, data):
        """
        Recursive helper to delete data from BST
        
        TODO: Implement delete with all three cases
        Algorithm:
        1. Base case: if node is None, return None
        
        2. Find the node to delete:
           - If data < node.data: recursively delete from left subtree
           - Else if data > node.data: recursively delete from right subtree
           - Else: node found, handle deletion cases below
        
        3. Deletion cases when node is found:
           
           Case 1 - Leaf node (no children):
           - If both node.left and node.right are None
           - Return None
           
           Case 2a - Only right child exists:
           - If node.left is None
           - Return node.right
           
           Case 2b - Only left child exists:
           - If node.right is None
           - Return node.left
           
           Case 3 - Two children:
           - Find minimum in right subtree (in-order successor)
           - Replace current node's data with successor's data
           - Recursively delete the successor from right subtree
        
        4. Return node
        """
        if node is None:
            return None
        
        
        if data < node.data:
            node.left = self._delete_recursive(node.left, data)
        elif data > node.data:
            node.right = self._delete_recursive(node.right, data)
        else:
            # Node found
            # Case 1: Leaf node (no children)
            if not node.left and not node.right:
                return None
            
            
            # Case 2: Node with one child
            if (node.left and not node.right) or (node.right and not node.left):
                if node.left is None:
                    return node.right
                else:
                    return node.left
            
            # Case 3: Node with two children
            succesor=node.right
            while succesor.left:
                succesor=succesor.left

            node.data=succesor.data
            node.right = self._delete_recursive(node.right, succesor.data)
   
        
        return node
    
    # ========== ADDITIONAL OPERATIONS - ALREADY IMPLEMENTED ==========
    
    def find_min(self):
        """Find minimum value in entire BST - ALREADY IMPLEMENTED"""
        if self.root is None:
            return None
        
        current = self.root
        while current.left is not None:
            current = current.left
        return current.data
    
    def find_max(self):
        """Find maximum value in entire BST - ALREADY IMPLEMENTED"""
        if self.root is None:
            return None
        
        current = self.root
        while current.right is not None:
            current = current.right
        return current.data
    
    def is_valid_bst(self):
        """Validate if tree maintains BST property - ALREADY IMPLEMENTED"""
        return self._is_valid_bst_helper(self.root, None, None)
    
    def _is_valid_bst_helper(self, node, min_val, max_val):
        """Helper to validate BST property - ALREADY IMPLEMENTED"""
        if node is None:
            return True
        
        # Check BST property
        if (min_val is not None and node.data <= min_val) or \
           (max_val is not None and node.data >= max_val):
            return False
        
        # Recursively validate left and right subtrees
        return (self._is_valid_bst_helper(node.left, min_val, node.data) and
                self._is_valid_bst_helper(node.right, node.data, max_val))
    
    def in_order(self, node=None):
        """In-order traversal (prints sorted values) - ALREADY IMPLEMENTED"""
        if node is None:
            node = self.root
        if node is None:
            return
        
        self.in_order(node.left)
        print(node.data, end=' ')
        self.in_order(node.right)


# Test code
if __name__ == "__main__":
    print("Testing Binary Search Tree...")
    
    bst = BinarySearchTree()
    
    # Test insert
    print("\n1. Testing INSERT:")
    values = [50, 30, 70, 20, 40, 60, 80]
    print(f"Inserting: {values}")
    for val in values:
        bst.insert(val)
    
    print("In-order traversal (should be sorted): ", end="")
    bst.in_order()
    print()
    
    # Test search
    print("\n2. Testing SEARCH:")
    test_values = [30, 60, 80, 25, 45, 75]
    for val in test_values:
        result = bst.search(val)
        print(f"Search {val}: {result}")
    
    # Test find min/max
    print("\n3. Testing FIND MIN/MAX:")
    print(f"Minimum: {bst.find_min()} (expected: 20)")
    print(f"Maximum: {bst.find_max()} (expected: 80)")
    
    # Test delete
    print("\n4. Testing DELETE:")
    
    print("\nDeleting 20 (leaf node):")
    bst.delete(20)
    print("After deletion: ", end="")
    bst.in_order()
    print()
    
    print("\nDeleting 30 (node with two children):")
    bst.delete(30)
    print("After deletion: ", end="")
    bst.in_order()
    print()
    
    print("\nDeleting 50 (root with two children):")
    bst.delete(50)
    print("After deletion: ", end="")
    bst.in_order()
    print()
    
    # Test BST validity
    print("\n5. Testing BST VALIDITY:")
    print(f"Is valid BST: {bst.is_valid_bst()}")
