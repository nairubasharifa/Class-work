import tkinter as tk
from tkinter import messagebox
from styles import HoverButton, BG_BLUE, TITLE_FONT, LABEL_FONT, LABEL_TEXT, ENTRY_FONT, create_scrollable_frame, PlaceholderEntry
from database import Database

class AddStudentPage(tk.Frame):
    def __init__(self, master, switch_page, user=None, db: Database = None):
        super().__init__(master, bg=BG_BLUE)
        self.switch_page = switch_page
        self.user = user
        self.db = db

        # Create scrollable frame
        canvas, scrollbar, scrollable_frame = create_scrollable_frame(self, BG_BLUE)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        center_frame = scrollable_frame.center

        # Top frame for navigation buttons
        self.top_frame = tk.Frame(center_frame, bg=BG_BLUE)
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
        self.logout_button.pack(side="right", padx=10)

        # Center container and page title
        # center_frame already obtained from scrollable_frame.center

        self.title_label = tk.Label(center_frame, text="Add Student", font=TITLE_FONT, bg=BG_BLUE, fg=LABEL_TEXT)
        self.title_label.pack(pady=20)

        # Student form
        tk.Label(center_frame, text="Student Name:", font=LABEL_FONT, bg=BG_BLUE, fg=LABEL_TEXT).pack(pady=(10, 2), anchor='center')
        self.name_entry = PlaceholderEntry(center_frame, placeholder="Student Name", font=ENTRY_FONT, width=30)
        self.name_entry.pack(pady=5, ipady=5)

        tk.Label(center_frame, text="Registration Number:", font=LABEL_FONT, bg=BG_BLUE, fg=LABEL_TEXT).pack(pady=(10, 2), anchor='center')
        self.reg_no_entry = PlaceholderEntry(center_frame, placeholder="Registration Number", font=ENTRY_FONT, width=30)
        self.reg_no_entry.pack(pady=5, ipady=5)

        tk.Label(center_frame, text="Email:", font=LABEL_FONT, bg=BG_BLUE, fg=LABEL_TEXT).pack(pady=(10, 2), anchor='center')
        self.email_entry = PlaceholderEntry(center_frame, placeholder="Email", font=ENTRY_FONT, width=30)
        self.email_entry.pack(pady=5, ipady=5)

        tk.Label(center_frame, text="Username (for login):", font=LABEL_FONT, bg=BG_BLUE, fg=LABEL_TEXT).pack(pady=(10, 2), anchor='center')
        self.username_entry = PlaceholderEntry(center_frame, placeholder="Username (login)", font=ENTRY_FONT, width=30)
        self.username_entry.pack(pady=5, ipady=5)

        tk.Label(center_frame, text="Password:", font=LABEL_FONT, bg=BG_BLUE, fg=LABEL_TEXT).pack(pady=(10, 2), anchor='center')
        self.password_entry = PlaceholderEntry(center_frame, placeholder="Password", show='*', font=ENTRY_FONT, width=30)
        self.password_entry.pack(pady=5, ipady=5)

        # Add Student button
        HoverButton(
            center_frame,
            text="Add Student",
            bg="#2ECC71",
            fg="white",
            font=("Helvetica", 14, "bold"),
            activebackground="#27AE60",
            command=self.add_student
        ).pack(pady=20, ipadx=25, ipady=12)

        # Back button
        HoverButton(
            center_frame,
            text="Back to Dashboard",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#357ABD",
            command=lambda: self.switch_page("teacher_dashboard", self.user)
        ).pack(pady=5, ipadx=20, ipady=8)

    def add_student(self):
        name = self.name_entry.get_value().strip()
        reg_no = self.reg_no_entry.get_value().strip()
        email = self.email_entry.get_value().strip()
        username = self.username_entry.get_value().strip()
        password = self.password_entry.get_value().strip()
        
        if not name or not reg_no or not email or not username or not password:
            messagebox.showwarning("Input Error", "Please fill in all fields.")
            return
        
        try:
            # Create user account for the student
            user_id = self.db.add_user(username, password, "student", approved=True)
            
            # Create student record linked to user account with email
            self.db.add_student(name, reg_no, email=email, user_id=user_id)
            
            messagebox.showinfo("Success", f"Student {name} added successfully!")
            
            # Clear all fields
            self.name_entry.clear()
            self.reg_no_entry.clear()
            self.email_entry.clear()
            self.username_entry.clear()
            self.password_entry.clear()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add student. Username, email, or registration number may already exist.\n{e}")