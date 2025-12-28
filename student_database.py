"""
StudentDatabase class using BST for student management
Students need to implement: All methods
"""

from binary_search_tree import BinarySearchTree
from student import Student

class StudentDatabase:
    def __init__(self):
        """
        Initialize student database with a BST
        
        TODO: Create a BinarySearchTree instance
        """
        # TODO: Your implementation here
        pass
    
    def add_student(self, student: Student):
        """
        Add a student to the database
        
        TODO: Insert student into the BST
        Hint: Use the BST's insert method
        """
        # TODO: Your implementation here
        pass
    
    def find_student(self, student_id: int):
        """
        Find a student by ID
        
        TODO: Search for student in BST
        Hint: You may need to implement a custom search that returns
        the student object, not just True/False
        Consider traversing the tree to find the matching ID
        """
        # TODO: Your implementation here
        pass
    
    def remove_student(self, student_id: int):
        """
        Remove a student from the database
        
        TODO: Delete student from BST by ID
        Hint: Similar to find_student, you may need a custom approach
        """
        # TODO: Your implementation here
        pass
    
    def display_all_students(self):
        """
        Display all students in sorted order (by ID)
        
        TODO: Perform in-order traversal of BST
        Hint: You may need to implement a custom in-order that handles
        Student objects
        """
        # TODO: Your implementation here
        pass
    
    def display_top_performers(self, min_gpa: float):
        """
        Display students with GPA >= min_gpa
        
        TODO: Traverse tree and filter by GPA
        Hint: Do an in-order traversal and print only students
        whose GPA meets the threshold
        """
        # TODO: Your implementation here
        pass


# Test code
if __name__ == "__main__":
    print("Testing Student Database...")
    
    db = StudentDatabase()
    
    # Test data
    students = [
        Student(12345, "Alice Johnson", 3.8),
        Student(23456, "Bob Smith", 3.2),
        Student(34567, "Charlie Brown", 3.9),
        Student(11111, "Diana Prince", 4.0),
        Student(99999, "Eve Wilson", 3.5),
        Student(45678, "Frank Miller", 3.7),
        Student(56789, "Grace Lee", 3.3),
        Student(67890, "Henry Davis", 3.6),
        Student(78901, "Ivy Chen", 3.9),
        Student(89012, "Jack Ryan", 3.4)
    ]
    
    # Add students
    print("\n1. Adding students to database...")
    for student in students:
        db.add_student(student)
    print("Done!")
    
    # Display all students
    print("\n2. All students (sorted by ID):")
    db.display_all_students()
    
    # Search for students
    print("\n3. Searching for specific students:")
    test_ids = [12345, 99999, 55555]
    for student_id in test_ids:
        result = db.find_student(student_id)
        if result:
            print(f"Found: {result}")
        else:
            print(f"Student {student_id} not found")
    
    # Display top performers
    print("\n4. Top performers (GPA >= 3.7):")
    db.display_top_performers(3.7)
    
    # Remove a student
    print("\n5. Removing student 23456...")
    db.remove_student(23456)
    print("After removal:")
    db.display_all_students()
