
from abc import ABC, abstractmethod
from typing import List, Optional
from database import Database
from student import Student


class Chatbot(ABC):
    def __init__(self, db: Database):
        self.db = db

    @abstractmethod
    def get_response(self, user_message: str):
        pass


class DummyBot(Chatbot):

    def __init__(self, db: Database):
        super().__init__(db=db)

    def get_response(self, user_message: str):
        if not user_message or not user_message.strip():
            return "Please enter a question."
        if self.db is None:
            return "Database connection is not available."
        text = user_message.strip().lower()
        if text == "select all students":
            return self.db.get_all_students()
        if text == "select students with gpa > 3":
            return self.db.select(table="students", condition="gpa > 3")
        if text == "select top 5 students":
            return self.db.get_top_5_students_by_gpa()

    
        return (
            "Sorry, this model isn't intelligent yet."
        )
     

class IntelligentBot(Chatbot):


    def __init__(self, db:Database):
        super().__init__(db=db)


    
