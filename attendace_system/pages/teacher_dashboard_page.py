# teacher_dashboard_page.py
import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from models.user import User
from styles import HoverButton, BG_PURPLE, BG_BLUE, TITLE_FONT, LABEL_TEXT, create_scrollable_frame

class TeacherDashboardPage(tk.Frame):
    def __init__(self, master, switch_page, user: User = None, db: Database = None):
        super().__init__(master, bg=BG_PURPLE)
        self.master = master
        self.switch_page = switch_page
        self.user = user
        self.db = db

        # Create scrollable frame
        self.canvas, self.scrollbar, self.scrollable_frame = create_scrollable_frame(self, BG_PURPLE)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        center = self.scrollable_frame.center

        # Top bar
        self.top_frame = tk.Frame(center, bg=BG_PURPLE)
        self.top_frame.pack(fill="x", pady=10, padx=10)

        # Home button
        HoverButton(
            self.top_frame,
            text="Home",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12, "bold"),
            command=lambda: self.switch_page("home")
        ).pack(side="left", padx=10, pady=5)

        # Logout button (redirects to login page)
        self.logout_button = HoverButton(
            self.top_frame,
            text="Logout",
            bg="#E74C3C",
            fg="white",
            font=("Helvetica", 12, "bold"),
            activebackground="#C0392B",
            command=lambda: self.switch_page("login")
        )
        self.logout_button.pack(side="right", padx=10)

        # Page title
        self.title_label = tk.Label(center, font=TITLE_FONT, bg=BG_PURPLE, fg=LABEL_TEXT)
        self.title_label.pack(pady=20)

        # Buttons frame
        self.button_frame = tk.Frame(center, bg=BG_PURPLE)
        self.button_frame.pack(pady=10)

        # Add student
        self.add_student_button = HoverButton(
            self.button_frame,
            text="Add Student",
            bg="#2ECC71",
            fg="white",
            font=("Helvetica", 11, "bold"),
            activebackground="#27AE60",
            command=lambda: self.switch_page("add_student", self.user)
        )
        self.add_student_button.pack(side="left", padx=8, ipadx=12, ipady=8)

        # View attendance
        self.view_attendance_button = HoverButton(
            self.button_frame,
            text="View Selected Attendance",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 11, "bold"),
            activebackground="#357ABD",
            command=self.view_selected_attendance
        )
        self.view_attendance_button.pack(side="left", padx=8, ipadx=12, ipady=8)

        # Reset Password
        self.reset_password_button = HoverButton(
            self.button_frame,
            text="Reset Student Password",
            bg="#FF8C42",
            fg="white",
            font=("Helvetica", 11, "bold"),
            activebackground="#E67E22",
            command=lambda: self.switch_page("reset_student_password", self.user)
        )
        self.reset_password_button.pack(side="left", padx=8, ipadx=12, ipady=8)

        # Delete student (navigate to delete page)
        self.delete_button = HoverButton(
            self.button_frame,
            text="Delete Student",
            bg="#E74C3C",
            fg="white",
            font=("Helvetica", 11, "bold"),
            activebackground="#C0392B",
            command=lambda: self.switch_page("delete_student", self.user)
        )
        self.delete_button.pack(side="left", padx=8, ipadx=12, ipady=8)

        # Change Password
        self.change_password_button = HoverButton(
            self.button_frame,
            text="Change My Password",
            bg="#8E44AD",
            fg="white",
            font=("Helvetica", 11, "bold"),
            activebackground="#9B59B6",
            command=lambda: self.switch_page("change_password", self.user)
        )
        self.change_password_button.pack(side="left", padx=8, ipadx=12, ipady=8)

        # Table frame for attendance
        self.table_frame = tk.Frame(center, bg=BG_PURPLE)
        self.table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Initialize dashboard
        self.update_user(user)

    def update_user(self, user: User):
        """Update dashboard after login"""
        self.user = user
        if self.user:
            self.title_label.config(text=f"Teacher Dashboard - Welcome {self.user.username}")
        else:
            self.title_label.config(text="Teacher Dashboard")
        self.show_attendance_list()

    def show_attendance_list(self):
        """Populate student attendance table"""
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        if not self.db:
            return

        students = self.db.get_students()
        if not students:
            tk.Label(self.table_frame, text="No student records found.", bg=BG_PURPLE, fg="white").pack()
            return

        columns = ("Name", "Last Attendance", "Status")
        self.tree = ttk.Treeview(self.table_frame, columns=columns, show="headings", selectmode="browse")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview", 
            background="#FFFFFF", 
            foreground="#2A2A2A", 
            rowheight=32, 
            fieldbackground="#FFFFFF",
            font=("Arial", 10)
        )
        style.configure("Treeview.Heading", font=("Arial", 11, "bold"), background="#4A90E2", foreground="white")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=180)

        attendance = self.db.get_attendance() if self.db else []

        for s in students:
            name = s[1]
            student_records = [a for a in attendance if a[0] == name]

            if student_records:
                last = student_records[-1]
                date = last[2]
                status = last[3]
            else:
                date = "-"
                status = "Absent"

            self.tree.insert("", "end", values=(name, date, status))

        self.tree.pack(fill="both", expand=True)

    def view_selected_attendance(self):
        """View full attendance history of selected student"""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("No selection", "Please select a student to view attendance.")
            return

        student_name = self.tree.item(selected_item, "values")[0]
        records = [a for a in self.db.get_attendance() if a[0] == student_name]

        if not records:
            messagebox.showinfo("Attendance", f"No attendance records for {student_name}.")
            return

        # Popup window
        popup = tk.Toplevel(self)
        popup.title(f"{student_name} Attendance History")
        popup.geometry("400x300")
        popup.config(bg=BG_PURPLE)

        columns = ("Date", "Status")
        tree = ttk.Treeview(popup, columns=columns, show="headings")
        tree.pack(fill="both", expand=True, padx=10, pady=10)

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=180)

        for r in records:
            tree.insert("", "end", values=(r[2], r[3]))  # r[2]=date, r[3]=status
