import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import datetime

class Database:
    def __init__(self, db_name="attendance.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create_tables()
        self.create_default_admin()

    def create_tables(self):
        # Users table
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('admin', 'teacher', 'student')),
            approved INTEGER DEFAULT 0
        )''')

        # Students table - add email and reg_no columns
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            reg_no TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE,
            user_id INTEGER,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )''')

        # Attendance table
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS attendance(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            date TEXT,
            status TEXT,
            FOREIGN KEY(student_id) REFERENCES students(id)
        )''')
        
        # Add email column to existing students table if it doesn't exist
        try:
            self.cursor.execute("ALTER TABLE students ADD COLUMN email TEXT UNIQUE")
            self.conn.commit()
        except sqlite3.OperationalError:
            # Column already exists
            pass
        
        self.conn.commit()

    def create_default_admin(self):
        """Create default admin if not exists"""
        self.cursor.execute("SELECT * FROM users WHERE role='admin'")
        if not self.cursor.fetchone():
            self.add_user("Admin", "Admin", "admin", approved=True)

    # --- User Methods ---
    def add_user(self, username, password, role, approved=False):
        hashed = generate_password_hash(password)
        approved_flag = 1 if approved or role == "student" else 0
        self.cursor.execute(
            "INSERT INTO users(username, password, role, approved) VALUES(?,?,?,?)",
            (username, hashed, role, approved_flag)
        )
        self.conn.commit()
        return self.cursor.lastrowid

    def get_user(self, username):
        self.cursor.execute("SELECT * FROM users WHERE username=?", (username,))
        return self.cursor.fetchone()
    
    def get_user_by_id(self, user_id):
        self.cursor.execute("SELECT * FROM users WHERE id=?", (user_id,))
        return self.cursor.fetchone()

    def validate_user(self, username, password):
        user = self.get_user(username)
        if not user:
            print(f"Debug: User '{username}' not found in database")
            return None
        
        # user structure: (id, username, password_hash, role, approved)
        password_hash = user[2]
        
        if check_password_hash(password_hash, password):
            print(f"Debug: Login successful for user '{username}'")
            return user
        else:
            print(f"Debug: Password mismatch for user '{username}'")
            return None
    
    def validate_user_by_email(self, email, password):
        """Validate user by email instead of username"""
        student = self.get_student_by_email(email)
        if not student:
            print(f"Debug: Student with email '{email}' not found")
            return None
        
        # student structure: (id, name, reg_no, email, user_id)
        user_id = student[4]
        user = self.get_user_by_id(user_id)
        
        if not user:
            print(f"Debug: User not found for student email '{email}'")
            return None
        
        # user structure: (id, username, password_hash, role, approved)
        password_hash = user[2]
        
        if check_password_hash(password_hash, password):
            print(f"Debug: Login successful for email '{email}'")
            return user
        else:
            print(f"Debug: Password mismatch for email '{email}'")
            return None
    
    def change_password(self, user_id, new_password):
        """Change password for a user"""
        hashed = generate_password_hash(new_password)
        self.cursor.execute("UPDATE users SET password=? WHERE id=?", (hashed, user_id))
        self.conn.commit()
    
    def reset_student_password(self, student_id, new_password):
        """Reset password for a student (teacher access)"""
        student = self.get_student_by_id(student_id)
        if not student:
            return False
        
        user_id = student[4]
        self.change_password(user_id, new_password)
        return True

    def approve_teacher(self, teacher_id):
        self.cursor.execute("UPDATE users SET approved=1 WHERE id=?", (teacher_id,))
        self.conn.commit()

    def get_pending_teachers(self):
        """Get all teachers pending approval"""
        self.cursor.execute("SELECT * FROM users WHERE role='teacher' AND approved=0")
        return self.cursor.fetchall()
    
    def get_all_teachers(self):
        """Get all teachers (approved and pending)"""
        self.cursor.execute("SELECT * FROM users WHERE role='teacher'")
        return self.cursor.fetchall()

    # --- Student Methods ---
    def add_student(self, name, reg_no, email=None, user_id=None):
        self.cursor.execute(
            "INSERT INTO students(name, reg_no, email, user_id) VALUES(?,?,?,?)",
            (name, reg_no, email, user_id)
        )
        self.conn.commit()
        return self.cursor.lastrowid

    def get_students(self):
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()

    def get_student_by_user(self, user_id):
        self.cursor.execute("SELECT * FROM students WHERE user_id=?", (user_id,))
        return self.cursor.fetchone()
    
    def get_student_by_id(self, student_id):
        self.cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
        return self.cursor.fetchone()
    
    def get_student_by_email(self, email):
        self.cursor.execute("SELECT * FROM students WHERE email=?", (email,))
        return self.cursor.fetchone()

    # --- Attendance Methods ---
    def mark_attendance(self, student_id, date, status):
        self.cursor.execute(
            "INSERT INTO attendance(student_id, date, status) VALUES(?,?,?)",
            (student_id, date, status)
        )
        self.conn.commit()

    def get_attendance(self):
        self.cursor.execute('''SELECT s.name, s.reg_no, a.date, a.status
                               FROM attendance a
                               JOIN students s ON a.student_id = s.id''')
        return self.cursor.fetchall()

    def has_marked_attendance_today(self, student_id):
        today = datetime.date.today().isoformat()
        self.cursor.execute(
            "SELECT * FROM attendance WHERE student_id=? AND date=?",
            (student_id, today)
        )
        return self.cursor.fetchone() is not None

    def get_student_attendance(self, student_id):
        self.cursor.execute(
            "SELECT date, status FROM attendance WHERE student_id=? ORDER BY date",
            (student_id,)
        )
        return self.cursor.fetchall()

    def delete_student(self, student_name):
        """Delete a student by name"""
        try:
            # First get the student ID
            self.cursor.execute("SELECT id FROM students WHERE name=?", (student_name,))
            student = self.cursor.fetchone()
            if not student:
                return False
            
            student_id = student[0]
            
            # Delete attendance records first (foreign key constraint)
            self.cursor.execute("DELETE FROM attendance WHERE student_id=?", (student_id,))
            
            # Delete the student record
            self.cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
            
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error deleting student: {e}")
            return False