# view_student_attendance_page.py
import tkinter as tk
from tkinter import ttk
from database import Database
from models.user import User
from styles import HoverButton, BG_BLUE, BG_PURPLE, create_scrollable_frame

class ViewStudentAttendancePage(tk.Frame):
    def __init__(self, master, switch_page, user: User = None, db: Database = None):
        super().__init__(master, bg=BG_PURPLE)
        self.switch_page = switch_page
        self.user = user
        self.db = db
        self.table_visible = False

        # Create scrollable frame
        self.canvas, self.scrollbar, self.scrollable_frame = create_scrollable_frame(self, BG_PURPLE)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        center = self.scrollable_frame.center

        # Top frame for navigation buttons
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

        # Logout button
        self.logout_button = HoverButton(
            self.top_frame,
            text="Logout",
            bg="#E74C3C",
            fg="white",
            font=("Helvetica", 12, "bold"),
            activebackground="#C0392B",
            command=lambda: self.switch_page("login")
        )
        self.logout_button.pack(side="right", padx=10, pady=5)

        # Title
        self.title_label = tk.Label(center, font=("Arial", 18, "bold"), bg=BG_PURPLE, fg="#2A2A2A")
        self.title_label.pack(pady=20)

        # Buttons frame
        buttons_frame = tk.Frame(center, bg=BG_PURPLE)
        buttons_frame.pack(pady=15)

        # View Attendance Button
        self.view_btn = HoverButton(
            buttons_frame,
            text="View My Attendance",
            bg="#2ECC71",
            fg="white",
            font=("Helvetica", 14, "bold"),
            activebackground="#27AE60",
            command=self.toggle_attendance_table
        )
        self.view_btn.pack(side="left", padx=10, ipadx=30, ipady=12)

        # Mark Attendance Button
        mark_btn = HoverButton(
            buttons_frame,
            text="Mark Attendance",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 13),
            activebackground="#357ABD",
            command=lambda: self.switch_page("mark_attendance", self.user)
        )
        mark_btn.pack(side="left", padx=10, ipadx=25, ipady=12)

        # Frame for table
        self.table_frame = tk.Frame(center, bg=BG_PURPLE)
        self.table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Back button
        back_btn = HoverButton(
            center,
            text="Back to Dashboard",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#357ABD",
            command=lambda: self.switch_page("dashboard", self.user)
        )
        back_btn.pack(pady=10, ipadx=20, ipady=8)

        # Initialize user
        self.update_user(user)

    def update_user(self, user: User):
        """Update user information"""
        self.user = user
        self.table_visible = False

        if not self.user:
            self.title_label.config(text="Attendance Records")
            return

        self.title_label.config(text=f"{self.user.username}'s Attendance")
    
    def toggle_attendance_table(self):
        """Toggle visibility of attendance table"""
        if self.table_visible:
            # Hide table
            for widget in self.table_frame.winfo_children():
                widget.destroy()
            self.view_btn.config(text="View My Attendance")
            self.table_visible = False
        else:
            # Show table
            self.show_attendance_table()
            self.view_btn.config(text="Hide Attendance")
            self.table_visible = True
    
    def show_attendance_table(self):
        """Display attendance table for the student"""
        # Clear previous table
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        if not self.user:
            tk.Label(self.table_frame, text="No user logged in.", bg=BG_PURPLE, fg="#2A2A2A").pack()
            return

        # Get student record
        student = self.db.get_student_by_user(self.user.user_id)
        if not student:
            tk.Label(self.table_frame, text="No student record found.", bg=BG_PURPLE, fg="#2A2A2A").pack()
            return

        student_id = student[0]

        # Get attendance
        records = self.db.get_student_attendance(student_id)
        if not records:
            tk.Label(
                self.table_frame, 
                text="No attendance records found.", 
                bg=BG_PURPLE, 
                fg="#2A2A2A",
                font=("Arial", 12)
            ).pack(pady=20)
            return

        # Treeview for records
        columns = ("Date", "Status")
        tree = ttk.Treeview(self.table_frame, columns=columns, show="headings", height=15)

        # Treeview styling
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#FFFFFF",
            foreground="#2A2A2A",
            rowheight=35,
            fieldbackground="#FFFFFF",
            font=("Arial", 11)
        )
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"), background="#4A90E2", foreground="white")

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=200, anchor="center")

        for r in records:
            tree.insert("", "end", values=(r[0], r[1]))

        tree.pack(fill="both", expand=True, padx=10, pady=10)
