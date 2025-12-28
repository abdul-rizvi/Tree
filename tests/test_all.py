"""
Unit tests for all implementations
Run with: python -m pytest tests/test_all.py
or simply: python tests/test_all.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from tree_node import TreeNode
from tree import Tree
from binary_tree_node import BinaryTreeNode
from binary_tree import BinaryTree
from binary_search_tree import BinarySearchTree
from student import Student
from student_database import StudentDatabase


def test_tree_node():
    """Test TreeNode basic functionality"""
    print("\nTesting TreeNode...")
    
    root = TreeNode("Root")
    child1 = TreeNode("Child1")
    child2 = TreeNode("Child2")
    
    root.add_child(child1)
    root.add_child(child2)
    
    assert root.get_degree() == 2, "Root should have 2 children"
    assert not root.is_leaf(), "Root should not be a leaf"
    assert child1.is_leaf(), "Child1 should be a leaf"
    assert child1.parent == root, "Child1's parent should be root"
    
    root.remove_child(child2)
    assert root.get_degree() == 1, "Root should have 1 child after removal"
    assert child2.parent is None, "Child2 should have no parent after removal"
    
    print("✓ TreeNode tests passed")


def test_binary_tree():
    """Test BinaryTree traversals"""
    print("\nTesting BinaryTree...")
    
    root = BinaryTreeNode('A')
    root.left = BinaryTreeNode('B')
    root.right = BinaryTreeNode('C')
    root.left.left = BinaryTreeNode('D')
    root.left.right = BinaryTreeNode('E')
    root.right.right = BinaryTreeNode('F')
    
    tree = BinaryTree(root)
    
    assert tree.height() == 3, "Tree height should be 3"
    assert tree.count_nodes() == 6, "Tree should have 6 nodes"
    assert tree.count_leaves() == 3, "Tree should have 3 leaves"
    
    print("✓ BinaryTree tests passed")


def test_bst_insert_search():
    """Test BST insert and search"""
    print("\nTesting BST insert and search...")
    
    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    
    for val in values:
        bst.insert(val)
    
    # Test search
    assert bst.search(30) == True, "Should find 30"
    assert bst.search(60) == True, "Should find 60"
    assert bst.search(25) == False, "Should not find 25"
    
    # Test min/max
    assert bst.find_min() == 20, "Min should be 20"
    assert bst.find_max() == 80, "Max should be 80"
    
    # Test BST validity
    assert bst.is_valid_bst(), "Should be a valid BST"
    
    print("✓ BST insert/search tests passed")


def test_bst_delete():
    """Test BST delete operation"""
    print("\nTesting BST delete...")
    
    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    
    for val in values:
        bst.insert(val)
    
    # Delete leaf
    bst.delete(20)
    assert bst.search(20) == False, "20 should be deleted"
    assert bst.is_valid_bst(), "Should still be valid BST after deleting leaf"
    
    # Delete node with two children
    bst.delete(30)
    assert bst.search(30) == False, "30 should be deleted"
    assert bst.is_valid_bst(), "Should still be valid BST after deleting node with two children"
    
    print("✓ BST delete tests passed")


def test_student():
    """Test Student class"""
    print("\nTesting Student class...")
    
    s1 = Student(12345, "Alice", 3.8)
    s2 = Student(23456, "Bob", 3.2)
    s3 = Student(12345, "Alice2", 3.9)
    
    assert s1 < s2, "12345 < 23456"
    assert s2 > s1, "23456 > 12345"
    assert s1 == s3, "Students with same ID should be equal"
    
    print("✓ Student tests passed")


def test_student_database():
    """Test StudentDatabase"""
    print("\nTesting StudentDatabase...")
    
    db = StudentDatabase()
    
    students = [
        Student(12345, "Alice", 3.8),
        Student(23456, "Bob", 3.2),
        Student(34567, "Charlie", 3.9),
    ]
    
    for student in students:
        db.add_student(student)
    
    # Test find
    result = db.find_student(12345)
    assert result is not None, "Should find student 12345"
    assert result.name == "Alice", "Found student should be Alice"
    
    # Test remove
    db.remove_student(23456)
    result = db.find_student(23456)
    assert result is None, "Student 23456 should be removed"
    
    print("✓ StudentDatabase tests passed")


def run_all_tests():
    """Run all tests"""
    print("=" * 60)
    print("RUNNING UNIT TESTS")
    print("=" * 60)
    
    tests = [
        test_tree_node,
        test_binary_tree,
        test_bst_insert_search,
        test_bst_delete,
        test_student,
        test_student_database,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"❌ {test.__name__} FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"❌ {test.__name__} ERROR: {e}")
            failed += 1
    
    print("\n" + "=" * 60)
    print(f"RESULTS: {passed} passed, {failed} failed")
    print("=" * 60)
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
