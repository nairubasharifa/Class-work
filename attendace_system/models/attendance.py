from datetime import datetime

class Attendance:
    def __init__(self, db, student_id):
        self.db = db
        self.student_id = student_id

    def mark_present(self):
        today = datetime.now().strftime("%Y-%m-%d")
        self.db.mark_attendance(self.student_id, today, "Present")

    @staticmethod
    def all(db):
        return db.get_attendance()
