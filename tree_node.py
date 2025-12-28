"""
TreeNode class for general tree implementation
Students need to implement: add_child() and remove_child()
"""

class TreeNode:
    def __init__(self, data):
        """Initialize node with data - ALREADY IMPLEMENTED"""
        self.data = data
        self.children = []
        self.parent = None
    
    def add_child(self, child_node):
        """
        Add a child node to this node
        
        TODO: Implement this method
        Hint: 
        - Set child_node's parent to self
        - Add child_node to self.children list
        """
        child_node.parent=self
        self.children.append(child_node)

    
    def remove_child(self, child_node):
        """
        Remove a child node from this node
        
        TODO: Implement this method
        Hint:
        - Remove child_node from self.children list
        - Set child_node's parent to None
        """
        self.children.remove(child_node)
        child_node.parent=None
    
    def get_children(self):
        """Return list of children - ALREADY IMPLEMENTED"""
        return self.children
    
    def get_data(self):
        """Return node data - ALREADY IMPLEMENTED"""
        return self.data
    
    def is_leaf(self):
        """Check if node is a leaf - ALREADY IMPLEMENTED"""
        return len(self.children) == 0
    
    def get_degree(self):
        """Return number of children - ALREADY IMPLEMENTED"""
        return len(self.children)
    
    def print_tree(self, level=0):
        """Print tree structure with indentation - ALREADY IMPLEMENTED"""
        prefix = "  " * level + "|--" if level > 0 else ""
        print(prefix + str(self.data))
        for child in self.children:
            child.print_tree(level + 1)


# Test code
if __name__ == "__main__":
    print("Testing TreeNode implementation...")
    
    # Create nodes
    root = TreeNode("Root")
    child1 = TreeNode("Child1")
    child2 = TreeNode("Child2")
    grandchild = TreeNode("Grandchild")
    
    # Test add_child
    root.add_child(child1)
    root.add_child(child2)
    child1.add_child(grandchild)
    
    # Print tree
    print("\nTree structure:")
    root.print_tree()
    
    # Test other methods
    print(f"\nRoot is leaf: {root.is_leaf()}")
    print(f"Child1 is leaf: {child1.is_leaf()}")
    print(f"Grandchild is leaf: {grandchild.is_leaf()}")
    print(f"Root degree: {root.get_degree()}")
    
    # Test remove_child
    print("\nRemoving Child2...")
    root.remove_child(child2)
    root.print_tree()

    #exercise 1.2
    root = TreeNode("/")
    home = TreeNode("home")
    var = TreeNode("var")
    etc = TreeNode("etc")

    user1=TreeNode("user1")
    user2=TreeNode("user2")

    log=TreeNode("Log")
    tmp=TreeNode("tmp")

    root.add_child(home)
    root.add_child(var)
    root.add_child(etc)
    home.add_child(user1)
    home.add_child(user2)
    var.add_child(log)
    var.add_child(tmp)

    root.print_tree()