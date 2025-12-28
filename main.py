"""
Main test file for all implementations
Run this file to test all components
"""

from tree_node import TreeNode
from tree import Tree
from binary_tree_node import BinaryTreeNode
from binary_tree import BinaryTree
from binary_search_tree import BinarySearchTree
from student import Student
from student_database import StudentDatabase

def test_tree_node():
    """Test TreeNode implementation"""
    print("=" * 60)
    print("TESTING TREENODE")
    print("=" * 60)
    
    root = TreeNode("Root")
    child1 = TreeNode("Child1")
    child2 = TreeNode("Child2")
    grandchild = TreeNode("Grandchild")
    
    root.add_child(child1)
    root.add_child(child2)
    child1.add_child(grandchild)
    
    print("\nTree structure:")
    root.print_tree()
    
    print(f"\nRoot degree: {root.get_degree()}")
    print(f"Child1 is leaf: {child1.is_leaf()}")
    print(f"Grandchild is leaf: {grandchild.is_leaf()}")
    
    print("\n✓ TreeNode tests completed\n")


def test_tree_traversals():
    """Test Tree traversal implementations"""
    print("=" * 60)
    print("TESTING TREE TRAVERSALS")
    print("=" * 60)
    
    # Create file system tree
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
    
    print("\n\n✓ Tree traversal tests completed\n")


def test_binary_tree():
    """Test BinaryTree implementation"""
    print("=" * 60)
    print("TESTING BINARY TREE")
    print("=" * 60)
    
    # Create test tree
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
    
    print("\n✓ Binary tree tests completed\n")


def test_bst():
    """Test BST implementation"""
    print("=" * 60)
    print("TESTING BINARY SEARCH TREE")
    print("=" * 60)
    
    bst = BinarySearchTree()
    
    # Test insert
    print("\n1. Testing INSERT:")
    values = [50, 30, 70, 20, 40, 60, 80]
    print(f"Inserting: {values}")
    for val in values:
        bst.insert(val)
    
    print("In-order traversal: ", end="")
    bst.in_order()
    print()
    
    # Test search
    print("\n2. Testing SEARCH:")
    for val in [30, 60, 25]:
        print(f"Search {val}: {bst.search(val)}")
    
    # Test delete
    print("\n3. Testing DELETE:")
    print("Deleting 20 (leaf)...")
    bst.delete(20)
    print("After deletion: ", end="")
    bst.in_order()
    
    print("\n\nDeleting 30 (two children)...")
    bst.delete(30)
    print("After deletion: ", end="")
    bst.in_order()
    
    print(f"\n\nMin: {bst.find_min()}, Max: {bst.find_max()}")
    print(f"Is valid BST: {bst.is_valid_bst()}")
    
    print("\n✓ BST tests completed\n")


def test_student_database():
    """Test Student Database implementation"""
    print("=" * 60)
    print("TESTING STUDENT DATABASE")
    print("=" * 60)
    
    db = StudentDatabase()
    
    students = [
        Student(12345, "Alice Johnson", 3.8),
        Student(23456, "Bob Smith", 3.2),
        Student(34567, "Charlie Brown", 3.9),
        Student(11111, "Diana Prince", 4.0),
        Student(99999, "Eve Wilson", 3.5),
        Student(45678, "Frank Miller", 3.7),
    ]
    
    print("\n1. Adding students...")
    for student in students:
        db.add_student(student)
    
    print("\n2. All students (sorted by ID):")
    db.display_all_students()
    
    print("\n3. Searching for student 12345:")
    result = db.find_student(12345)
    if result:
        print(f"Found: {result}")
    
    print("\n4. Top performers (GPA >= 3.7):")
    db.display_top_performers(3.7)
    
    print("\n5. Removing student 23456...")
    db.remove_student(23456)
    print("After removal:")
    db.display_all_students()
    
    print("\n✓ Student database tests completed\n")


def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("CO2030 LAB 01 - COMPREHENSIVE TEST SUITE")
    print("=" * 60 + "\n")
    
    try:
        test_tree_node()
        test_tree_traversals()
        test_binary_tree()
        test_bst()
        test_student_database()
        
        print("=" * 60)
        print("ALL TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        print("Some implementations may be incomplete.")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
