class Student:
    def __init__(self, student_id=None, name=None, age=None, gpa=None):
        """Initialize a Student with their information"""
        self.student_id = student_id
        self.name = name
        self.age = age
        self.gpa = gpa
    
    def update(self, name=None, age=None, gpa=None):
        """Update student information - only updates provided fields"""
        if name:
            self.name = name
        if age:
            self.age = age
        if gpa is not None:  ##because 0.0 gpa
            self.gpa = gpa
    
    def to_dict(self):
        """Convert student to dictionary for database operations"""
        return {
            'id': self.student_id,
            'name': self.name,
            'age': self.age,
            'gpa': self.gpa
        }
    
    