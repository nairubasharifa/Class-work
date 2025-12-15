import tkinter as tk
from tkinter import messagebox

# Local database module
from database import Database

# Pages
from pages.home_page import HomePage
from pages.about_page import AboutPage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from pages.dashboard_page import DashboardPage
from pages.add_student_page import AddStudentPage
from pages.mark_attendance_page import MarkAttendancePage
from pages.view_student_attendance_page import ViewStudentAttendancePage
from pages.teacher_dashboard_page import TeacherDashboardPage
from pages.delete_student_page import DeleteStudentPage
from pages.change_password_page import ChangePasswordPage
from pages.reset_student_password_page import ResetStudentPasswordPage
from pages.admin_dashboard_page import AdminDashboardPage
from pages.approve_teachers_page import ApproveTeachersPage

# Shared database instance
db = Database()


class AttendanceApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Student Attendance Monitoring System")
        self.geometry("800x600")
        self.resizable(True, True)

        self.user = None  # Currently logged-in user
        self.frames = {}

        # Pages that do not require a logged-in user
        self.frames["home"] = HomePage(self, self.show_frame)
        self.frames["about"] = AboutPage(self, self.show_frame)
        self.frames["login"] = LoginPage(self, self.show_frame, db)
        self.frames["signup"] = SignupPage(self, self.show_frame, db)

        # Place non-user pages
        for frame in self.frames.values():
            frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Show home page initially
        self.show_frame("home")

    def show_frame(self, key, user=None):
        """Show the requested page, creating user-dependent pages dynamically."""
        # Update user if provided, otherwise keep existing user
        if user is not None:
            self.user = user

        # Remove old user-dependent pages if they exist
        user_pages = [
            "dashboard", "mark_attendance", "view_student_attendance", "change_password",
            "teacher_dashboard", "add_student", "delete_student", "reset_student_password",
            "admin_dashboard", "approve_teachers"
        ]
        for page in user_pages:
            if page in self.frames:
                self.frames[page].destroy()
                del self.frames[page]

        # Student pages - create all student pages together
        student_pages = ["dashboard", "mark_attendance", "view_student_attendance", "change_password"]
        if key in student_pages and self.user:
            self.frames["dashboard"] = DashboardPage(self, self.show_frame, self.user)
            self.frames["mark_attendance"] = MarkAttendancePage(self, self.show_frame, self.user, db)
            self.frames["view_student_attendance"] = ViewStudentAttendancePage(self, self.show_frame, self.user, db)
            self.frames["change_password"] = ChangePasswordPage(self, self.show_frame, self.user, db)
            
            # Place all student frames
            for frame_key in student_pages:
                self.frames[frame_key].place(relx=0, rely=0, relwidth=1, relheight=1)

        # Teacher pages - create all teacher pages together
        teacher_pages = ["teacher_dashboard", "add_student", "delete_student", "reset_student_password", "change_password"]
        if key in teacher_pages and self.user:
            self.frames["teacher_dashboard"] = TeacherDashboardPage(self, self.show_frame, self.user, db)
            self.frames["add_student"] = AddStudentPage(self, self.show_frame, self.user, db)
            self.frames["delete_student"] = DeleteStudentPage(self, self.show_frame, self.user, db)
            self.frames["reset_student_password"] = ResetStudentPasswordPage(self, self.show_frame, self.user, db)
            self.frames["change_password"] = ChangePasswordPage(self, self.show_frame, self.user, db)
            
            # Place all teacher frames
            for frame_key in teacher_pages:
                self.frames[frame_key].place(relx=0, rely=0, relwidth=1, relheight=1)

        # Admin pages - create all admin pages together
        admin_pages = ["admin_dashboard", "approve_teachers", "change_password"]
        if key in admin_pages and self.user:
            self.frames["admin_dashboard"] = AdminDashboardPage(self, self.show_frame, self.user, db)
            self.frames["approve_teachers"] = ApproveTeachersPage(self, self.show_frame, self.user, db)
            if "change_password" not in self.frames:
                self.frames["change_password"] = ChangePasswordPage(self, self.show_frame, self.user, db)
            
            # Place all admin frames
            for frame_key in admin_pages:
                self.frames[frame_key].place(relx=0, rely=0, relwidth=1, relheight=1)

        frame = self.frames.get(key)
        if frame:
            frame.tkraise()
        else:
            messagebox.showerror("Error", f"Page '{key}' does not exist.")


if __name__ == "__main__":
    app = AttendanceApp()
    app.mainloop()