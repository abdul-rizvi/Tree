"""
Tree class with traversal algorithms
Students need to implement: pre_order_recursive() and post_order_recursive()
"""

from tree_node import TreeNode

class Tree:
    def __init__(self, root):
        """Initialize tree with root node"""
        self.root = root
    
    def pre_order_recursive(self, node=None):
        """
        Pre-order traversal: Root -> Children
        
        TODO: Implement recursive pre-order traversal
        Algorithm:
        1. If node is None, set it to self.root
        2. If node is still None, return
        3. Print/visit current node's data
        4. Recursively traverse each child
        """
        if node is None:
            node=self.root
        if node is None:
            return
        print(node.data, end=' ')
        for child in node.get_children():
            self.pre_order_recursive(child)
    
    def post_order_recursive(self, node=None):
        """
        Post-order traversal: Children -> Root
        
        TODO: Implement recursive post-order traversal
        Algorithm:
        1. If node is None, set it to self.root
        2. If node is still None, return
        3. Recursively traverse each child
        4. Print/visit current node's data
        """
        if node is None:
            node=self.root
        if node is None:
            return
        
        for child in node.get_children():
            self.post_order_recursive(child)
            
        print(node.data, end=' ')
    
    # ITERATIVE VERSIONS - ALREADY IMPLEMENTED
    def pre_order_iterative(self):
        """Pre-order iterative traversal - ALREADY IMPLEMENTED"""
        if self.root is None:
            return
        
        stack = [self.root]
        while stack:
            node = stack.pop()
            print(node.data, end=' ')
            # Add children in reverse order so they're processed left-to-right
            for child in reversed(node.get_children()):
                stack.append(child)
    
    def post_order_iterative(self):
        """Post-order iterative traversal - ALREADY IMPLEMENTED"""
        if self.root is None:
            return
        
        # Use two stacks
        stack1 = [self.root]
        stack2 = []
        
        # Push nodes to stack2 in reverse post-order
        while stack1:
            node = stack1.pop()
            stack2.append(node)
            for child in node.get_children():
                stack1.append(child)
        
        # Pop from stack2 to get post-order
        while stack2:
            print(stack2.pop().data, end=' ')


# Test code
if __name__ == "__main__":
    print("Testing Tree traversals...")
    
    # Create a file system tree
    root = TreeNode("Root")
    home = TreeNode("home")
    var = TreeNode("var")
    etc = TreeNode("etc")
    
    user1 = TreeNode("user1")
    user2 = TreeNode("user2")
    log = TreeNode("log")
    tmp = TreeNode("tmp")
    
    root.add_child(home)
    root.add_child(var)
    root.add_child(etc)
    
    home.add_child(user1)
    home.add_child(user2)
    
    var.add_child(log)
    var.add_child(tmp)
    
    tree = Tree(root)
    
    print("\nTree structure:")
    root.print_tree()
    
    print("\n\nPre-order recursive: ", end="")
    tree.pre_order_recursive()
    
    print("\nPre-order iterative: ", end="")
    tree.pre_order_iterative()
    
    print("\n\nPost-order recursive: ", end="")
    tree.post_order_recursive()
    
    print("\nPost-order iterative: ", end="")
    tree.post_order_iterative()
    print()
