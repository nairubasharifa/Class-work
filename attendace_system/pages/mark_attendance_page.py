import tkinter as tk
from tkinter import messagebox
from database import Database
from models.user import User
import datetime

# Import your styles
from styles import (
    HoverButton,
    BG_BLUE,
    BG_PURPLE,
    TITLE_FONT,
    LABEL_FONT,
    LABEL_TEXT,
    create_scrollable_frame
)


class MarkAttendancePage(tk.Frame):
    def __init__(self, master, switch_page, user=None, db=None):
        super().__init__(master, bg=BG_BLUE)
        self.master = master
        self.switch_page = switch_page
        self.user = user
        self.db = db

        # container placement handled by main app

        # Create scrollable frame
        self.canvas, self.scrollbar, self.scrollable_frame = create_scrollable_frame(self, BG_BLUE)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        center = self.scrollable_frame.center

        # Top frame for navigation buttons
        self.top_frame = tk.Frame(center, bg=BG_BLUE)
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

        # Title label placeholder
        self.title_label = tk.Label(center, font=TITLE_FONT, bg=BG_BLUE, fg=LABEL_TEXT)
        self.title_label.pack(pady=20)

        # Frame for buttons / attendance actions
        self.content_frame = tk.Frame(center, bg=BG_BLUE)
        self.content_frame.pack(pady=10)

        # Back button
        self.back_btn = HoverButton(
            center,
            text="Back to Dashboard",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#357ABD",
            command=lambda: self.switch_page("dashboard", self.user)
        )
        self.back_btn.pack(side="bottom", pady=15, ipadx=20, ipady=8)

        # Populate page content if user exists
        self.update_user(user)

    def update_user(self, user):
        """Update the page with the logged-in user"""
        self.user = user

        # Clear content frame
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        if not self.user:
            self.title_label.config(text="Mark Attendance")
            return

        self.title_label.config(text=f"Mark Attendance - {self.user.username}")

        # Check student record
        student = self.db.get_student_by_user(self.user.user_id)
        if not student:
            tk.Label(self.content_frame, text="No student record found.", font=LABEL_FONT, bg=BG_BLUE, fg=LABEL_TEXT).pack(pady=10)
            return

        self.student_id = student[0]

        # Check if attendance already marked
        if self.db.has_marked_attendance_today(self.student_id):
            tk.Label(
                self.content_frame,
                text="You have already marked attendance today!",
                font=LABEL_FONT,
                bg=BG_BLUE,
                fg="red"
            ).pack(pady=10)
        else:
            mark_btn = HoverButton(
                self.content_frame,
                text="Mark Present",
                bg="#2ECC71",
                fg="white",
                font=("Helvetica", 14, "bold"),
                activebackground="#27AE60",
                command=self.mark_present
            )
            mark_btn.pack(pady=15, ipadx=30, ipady=12)

        # View attendance history
        view_btn = HoverButton(
            self.content_frame,
            text="View My Attendance",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 13),
            activebackground="#357ABD",
            command=self.view_attendance
        )
        view_btn.pack(pady=10, ipadx=25, ipady=10)

    def mark_present(self):
        today = datetime.date.today().isoformat()
        self.db.mark_attendance(self.student_id, today, "Present")
        tk.messagebox.showinfo("Success", "Attendance marked for today.")
        self.update_user(self.user)  # Refresh UI

    def view_attendance(self):
        records = self.db.get_student_attendance(self.student_id)
        if not records:
            tk.messagebox.showinfo("Attendance", "No attendance records yet.")
            return

        # Pop-up window
        top = tk.Toplevel(self, bg=BG_PURPLE)
        top.title(f"{self.user.username}'s Attendance")
        top.geometry("380x350")

        tk.Label(
            top,
            text="Date\t\tStatus",
            font=("Helvetica", 14, "bold"),
            bg=BG_PURPLE,
            fg=LABEL_TEXT
        ).pack(pady=10)

        # Display attendance rows
        for r in records:
            tk.Label(
                top,
                text=f"{r[0]}\t\t{r[1]}",
                font=("Helvetica", 12),
                bg=BG_PURPLE,
                fg=LABEL_TEXT,
                anchor="w"
            ).pack(fill="x", padx=20)
