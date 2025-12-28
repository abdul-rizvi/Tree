# CO2030 Lab 01 - Trees and Binary Search Trees
## Template Code Package

This template package provides structured code files for implementing tree data structures and Binary Search Trees (BST).

## 📁 File Structure

```
CO2030_Lab_Trees_Template/
├── tree_node.py              # Section 1: TreeNode implementation
├── tree.py                   # Section 2: Tree traversals
├── binary_tree_node.py       # Section 3: BinaryTreeNode
├── binary_tree.py            # Section 3: BinaryTree traversals
├── binary_search_tree.py     # Section 4: BST operations
├── student.py                # Section 5: Student class
├── student_database.py       # Section 5: Student database
├── main.py                   # Comprehensive test suite
├── tests/
│   └── test_all.py          # Unit tests
└── README.md                # This file
```

## ✏️ What You Need to Implement

### Section 1: TreeNode (tree_node.py)
**TODO Methods:**
- `add_child(child_node)` - Add a child to the node
- `remove_child(child_node)` - Remove a child from the node

**Already Provided:**
- `__init__()`, `get_children()`, `get_data()`, `is_leaf()`, `get_degree()`, `print_tree()`

### Section 2: Tree Traversals (tree.py)
**TODO Methods:**
- `pre_order_recursive()` - Pre-order traversal (Root → Children)
- `post_order_recursive()` - Post-order traversal (Children → Root)

**Already Provided:**
- `pre_order_iterative()`, `post_order_iterative()`

### Section 3: Binary Trees (binary_tree_node.py + binary_tree.py)
**TODO Methods:**
- `BinaryTreeNode.__init__()` - Full initialization
- `in_order()` - Left → Root → Right traversal
- `pre_order()` - Root → Left → Right traversal  
- `post_order()` - Left → Right → Root traversal

**Already Provided:**
- `height()`, `count_nodes()`, `count_leaves()`

### Section 4: Binary Search Tree (binary_search_tree.py)
**TODO Methods:**
- `_insert_recursive()` - Recursive insert helper
- `_search_recursive()` - Recursive search helper
- `search_iterative()` - Iterative search
- `_delete_recursive()` - Delete with 3 cases
- `_find_min()` - Find minimum in subtree

**Already Provided:**
- `insert_iterative()`, `find_min()`, `find_max()`, `is_valid_bst()`, `in_order()`

### Section 5: Student Database (student.py + student_database.py)
**TODO Methods:**
- All methods in both files need complete implementation

## 🚀 How to Use This Template

### 1. Setup
```bash
# Navigate to the template directory
cd Lab01

# Verify Python installation
python --version  # Should be 3.8 or higher
```

### 2. Development Workflow

**Step 1: Implement Section 1 (TreeNode)**
```bash
# Edit tree_node.py and implement TODO methods
python tree_node.py  # Test your implementation
```

**Step 2: Implement Section 2 (Tree Traversals)**
```bash
# Edit tree.py and implement TODO methods
python tree.py  # Test your implementation
```

**Step 3: Implement Section 3 (Binary Trees)**
```bash
# Edit binary_tree_node.py and binary_tree.py
python binary_tree_node.py  # Test node
python binary_tree.py       # Test traversals
```

**Step 4: Implement Section 4 (BST)**
```bash
# Edit binary_search_tree.py
python binary_search_tree.py  # Test BST operations
```

**Step 5: Implement Section 5 (Student Database)**
```bash
# Edit student.py and student_database.py
python student.py           # Test Student class
python student_database.py  # Test database
```

### 3. Run Comprehensive Tests
```bash
# Test all implementations together
python main.py
```

## 📝 Code Conventions

### TODO Comments
All methods you need to implement are marked with:
```python
# TODO: Your implementation here
```

### Already Implemented
Pre-filled methods are marked with:
```python
"""Method description - ALREADY IMPLEMENTED"""
```

### Hints and Algorithms
Each TODO includes:
- Clear algorithm steps
- Implementation hints
- Expected behavior

## ✅ Testing Your Code

### Individual File Tests
Each file has its own test code at the bottom:
```python
if __name__ == "__main__":
    # Test code here
```

Run individual tests:
```bash
python tree_node.py
python tree.py
python binary_tree.py
python binary_search_tree.py
python student_database.py
```

### Comprehensive Testing
Run all tests together:
```bash
python main.py
```

Expected output:
```
============================================================
CO2030 LAB 01 - COMPREHENSIVE TEST SUITE
============================================================

============================================================
TESTING TREENODE
============================================================
[Test output...]

✓ TreeNode tests completed

[... more tests ...]

============================================================
ALL TESTS COMPLETED SUCCESSFULLY!
============================================================
```

## 🔍 Debugging Tips

### Common Issues

1. **AttributeError: 'NoneType' object has no attribute 'data'**
   - Check if you're handling None cases in recursive functions
   - Verify base cases in traversals

2. **Pass statement still in code**
   - Remove `pass` after implementing your method
   - Make sure you're returning appropriate values

3. **Infinite recursion**
   - Check base cases are correct
   - Verify you're making progress toward base case

4. **Wrong traversal output**
   - Double-check order: pre-order (Root-Left-Right), in-order (Left-Root-Right), post-order (Left-Right-Root)
   - Verify recursive calls are in correct order

### Debug Mode
Add print statements to trace execution:
```python
def _insert_recursive(self, node, data):
    print(f"Inserting {data} at node {node.data if node else 'None'}")
    # ... rest of implementation
```

## 📊 Expected Outputs

### Binary Tree Traversal Example
For tree:
```
      A
     / \
    B   C
   / \   \
  D   E   F
```

Expected outputs:
- Pre-order: A B D E C F
- In-order: D B E A C F  
- Post-order: D E B F C A
- Height: 3
- Total nodes: 6
- Leaf nodes: 3 (D, E, F)

### BST Operations Example
After inserting [50, 30, 70, 20, 40, 60, 80]:
```
        50
       /  \
      30   70
     / \   / \
    20 40 60 80
```

- In-order: 20 30 40 50 60 70 80 (sorted!)
- Min: 20
- Max: 80
- Search 40: True
- Search 25: False

## 📚 Resources

### Documentation
- Python Official Docs: https://docs.python.org/3/
- Data Structures Reference: Course LMS

### Visualization Tools
- Binary Search Tree Visualizer: https://visualgo.net/en/bst
- Tree Traversal Visualizer: https://www.cs.usfca.edu/~galles/visualization/

### Getting Help
1. Review lecture notes and lab sheet
2. Check the provided "Already Implemented" methods as examples
3. Use print statements to debug
4. Ask instructors during lab session
5. Collaborate with peers (but write your own code!)

## ⚠️ Important Reminders

1. **Remove `pass` statements** after implementing methods
2. **Test frequently** - don't wait until all code is written
3. **Read TODO comments carefully** - they contain algorithm steps
4. **Use provided methods** - they can help test your implementations
5. **Handle edge cases** - empty trees, None nodes, single nodes

## 📦 Submission

When complete, your submission should include:
1. All .py files with completed implementations
2. main.py showing successful test execution
3. Screenshots of test outputs
4. Lab report (separate PDF)

Good luck with your implementation! 🚀
