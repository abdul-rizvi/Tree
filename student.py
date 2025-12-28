"""
Student class for student database application
Students need to implement: Full class with comparison methods
"""

class Student:
    def __init__(self, student_id: int, name: str, gpa: float):
        """
        Initialize Student object
        
        TODO: Implement initialization
        Store student_id, name, and gpa as attributes
        """
        # TODO: Your implementation here
        pass
    
    def __lt__(self, other):
        """
        Less than comparison based on student ID
        
        TODO: Implement less than comparison
        Return True if self.student_id < other.student_id
        """
        # TODO: Your implementation here
        pass
    
    def __gt__(self, other):
        """
        Greater than comparison based on student ID
        
        TODO: Implement greater than comparison
        Return True if self.student_id > other.student_id
        """
        # TODO: Your implementation here
        pass
    
    def __eq__(self, other):
        """
        Equality comparison based on student ID
        
        TODO: Implement equality comparison
        Return True if self.student_id == other.student_id
        """
        # TODO: Your implementation here
        pass
    
    def __str__(self):
        """
        String representation of student
        
        TODO: Implement string representation
        Return a formatted string like: "ID: 12345, Name: Alice Johnson, GPA: 3.8"
        """
        # TODO: Your implementation here
        pass
    
    def __repr__(self):
        """Object representation"""
        return self.__str__()


# Test code
if __name__ == "__main__":
    print("Testing Student class...")
    
    # Create students
    s1 = Student(12345, "Alice Johnson", 3.8)
    s2 = Student(23456, "Bob Smith", 3.2)
    s3 = Student(11111, "Charlie Brown", 3.9)
    
    print("\nStudent objects:")
    print(s1)
    print(s2)
    print(s3)
    
    print("\nComparison tests:")
    print(f"s1 < s2: {s1 < s2}")
    print(f"s1 > s3: {s1 > s3}")
    print(f"s1 == s1: {s1 == s1}")
    print(f"s1 == s2: {s1 == s2}")
