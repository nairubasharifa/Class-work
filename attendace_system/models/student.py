from database import Database

class Student:
    def __init__(self, db: Database, student_id=None, name=None, reg_no=None, user_id=None):
        self.db = db
        self.student_id = student_id
        self.name = name
        self.reg_no = reg_no
        self.user_id = user_id

    def save(self):
        self.db.add_student(self.name, self.reg_no, self.user_id)

    @staticmethod
    def all(db):
        return db.get_students()

    @staticmethod
    def find_by_user(db, user_id):
        return db.get_student_by_user(user_id)
