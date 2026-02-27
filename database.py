import mysql.connector as MySQLdb

class Database:
    def __init__(self, database, host="localhost", user="root", password=""):
        self.host = host
        self.database = database
        self.user = user
        self.password = password
        self.db = None

    def connect(self):
        if self.db is not None:
            return self.db
        try:
            self.db = MySQLdb.connect(
                database=self.database, 
                host=self.host, 
                user=self.user, 
                password=self.password
            )
            return self.db
        except Exception as e:
            print("Error connecting to database:", e)
            self.db = None
            return None
        
    def close(self):
        if self.db is not None:
            self.db.close()
            self.db = None

    def insert_student(self, name: str, age: int, gpa: float):
        db = self.connect()
        if db is None:
            return False
        cursor = db.cursor()
        try:
            query = "INSERT INTO students (name, age, gpa) VALUES (%s, %s, %s)"
            cursor.execute(query, (name, age, gpa))  
            db.commit()
            return True
        except Exception as e:
            print("Error inserting student:", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            
    
    def get_all_students(self):
        db = self.connect()
        if db is None:
            return None
        cursor = db.cursor()
        try:
            query = "SELECT * FROM students"
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            print("Error getting students:", e)
            return None
        finally:
            cursor.close()
        

    def get_student_by_id(self, student_id: int):
        db = self.connect()
        if db is None:
            return None
        cursor = db.cursor()
        try:
            query = "SELECT * FROM students WHERE id = %s"
            cursor.execute(query, (student_id,))
            return cursor.fetchone()
        except Exception as e:
            print("Error getting student:", e)
            return None
        finally:
            cursor.close()

        
    
    def select(self, table, columns="*", condition=""):
        db = self.connect()
        cursor = db.cursor()
        try:
            if condition:
                query = "SELECT %s FROM %s WHERE %s" % (columns, table, condition)
            else:
                query = "SELECT %s FROM %s" % (columns, table)

            cursor.execute(query)
            return cursor.fetchall()

        except Exception as e:
            print("Error selecting data:", e)
            return None

        finally:
            cursor.close()



    def update_student(self, student_id: int, name: str, age: int, gpa: float):
        db = self.connect()
        if db is None:
            return False
        cursor = db.cursor()
        try:
            query = "UPDATE students SET name = %s, age = %s, gpa = %s WHERE id = %s"
            cursor.execute(query, (name, age, gpa, student_id))
            db.commit()
            return True
        except Exception as e:
            print("Error updating student:", e)
            db.rollback()
            return False
        finally:
            cursor.close()

    def delete_student(self, student_id: int):
        db = self.connect()
        if db is None:
            return False
        cursor = db.cursor()
        try:
            query = "DELETE FROM students WHERE id = %s"
            cursor.execute(query, (student_id,))
            db.commit()
            return True
        except Exception as e:
            print("Error deleting student:", e)
            db.rollback()
            return False
        finally:
            cursor.close()


    def get_top_5_students_by_gpa(self):
        """
        Return the top 5 students ordered by GPA descending.
        """
        db = self.connect()
        if db is None:
            return None
        cursor = db.cursor()
        try:
            query = "SELECT * FROM students ORDER BY gpa DESC LIMIT 5"
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            print("Error getting top 5 students by GPA:", e)
            return None
        finally:
            cursor.close()