class User:
    def __init__(self, user_id, username, role, approved):
        self.user_id = user_id
        self.username = username
        self.role = role
        self.approved = approved

    def is_student(self):
        return self.role == "student"

    def is_teacher(self):
        return self.role == "teacher"
    
    def is_admin(self):
        return self.role == "admin"

    def is_approved(self):
        return self.approved
