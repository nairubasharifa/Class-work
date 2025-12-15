import tkinter as tk
from tkinter import messagebox
from database import Database
from models.user import User

# Import styles
from styles import HoverButton, BG_BLUE, TITLE_FONT, LABEL_FONT, LABEL_TEXT, ENTRY_FONT, create_scrollable_frame, PlaceholderEntry

class ChangePasswordPage(tk.Frame):
    def __init__(self, master, switch_page, user: User = None, db: Database = None):
        super().__init__(master, bg=BG_BLUE)
        self.switch_page = switch_page
        self.user = user
        self.db = db
        # placement handled by main app
        self.create_widgets()

    def create_widgets(self):
        # Create scrollable frame
        canvas, scrollbar, scrollable_frame = create_scrollable_frame(self, BG_BLUE)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Top frame for home button
        top_frame = tk.Frame(scrollable_frame, bg=BG_BLUE)
        top_frame.pack(fill="x", pady=10, padx=10)

        # Home button
        HoverButton(
            top_frame,
            text="Home",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12, "bold"),
            command=lambda: self.switch_page("home")
        ).pack(side="left", padx=10, pady=5)

        # Logout button
        HoverButton(
            top_frame,
            text="Logout",
            bg="#E74C3C",
            fg="white",
            font=("Helvetica", 12, "bold"),
            activebackground="#C0392B",
            command=lambda: self.switch_page("login")
        ).pack(side="right", padx=10, pady=5)

        # Centered container
        center_frame = tk.Frame(scrollable_frame, bg=BG_BLUE)
        center_frame.pack(expand=True, pady=30)

        # Title
        tk.Label(
            center_frame,
            text="Change Password",
            font=TITLE_FONT,
            bg=BG_BLUE,
            fg=LABEL_TEXT
        ).pack(pady=10)

        # Inner frame for entries
        entry_frame = tk.Frame(center_frame, bg=BG_BLUE)
        entry_frame.pack(pady=10)

        # Current Password
        tk.Label(entry_frame, text="Current Password", font=LABEL_FONT, bg=BG_BLUE, fg=LABEL_TEXT).pack(pady=(0, 5), anchor='center')
        self.current_password = PlaceholderEntry(entry_frame, placeholder="Current Password", show='*', font=ENTRY_FONT, width=30)
        self.current_password.pack(pady=5, ipady=5)

        # New Password
        tk.Label(entry_frame, text="New Password", font=LABEL_FONT, bg=BG_BLUE, fg=LABEL_TEXT).pack(pady=(15, 5), anchor='center')
        self.new_password = PlaceholderEntry(entry_frame, placeholder="New Password", show='*', font=ENTRY_FONT, width=30)
        self.new_password.pack(pady=5, ipady=5)

        # Confirm New Password
        tk.Label(entry_frame, text="Confirm New Password", font=LABEL_FONT, bg=BG_BLUE, fg=LABEL_TEXT).pack(pady=(15, 5), anchor='center')
        self.confirm_password = PlaceholderEntry(entry_frame, placeholder="Confirm New Password", show='*', font=ENTRY_FONT, width=30)
        self.confirm_password.pack(pady=5, ipady=5)

        # Change Password button
        change_btn = HoverButton(
            center_frame,
            text="Change Password",
            bg="#2ECC71",
            fg="white",
            font=("Helvetica", 14, "bold"),
            activebackground="#27AE60",
            command=self.change_password
        )
        change_btn.pack(pady=25, ipadx=25, ipady=12)

        # Back button
        back_btn = HoverButton(
            center_frame,
            text="Back to Dashboard",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#357ABD",
            command=self.go_back
        )
        back_btn.pack(pady=5, ipadx=20, ipady=8)

    def change_password(self):
        current = self.current_password.get_value().strip()
        new = self.new_password.get_value().strip()
        confirm = self.confirm_password.get_value().strip()

        if not current or not new or not confirm:
            messagebox.showwarning("Input Error", "All fields are required.")
            return

        if new != confirm:
            messagebox.showerror("Error", "New passwords do not match.")
            return

        if len(new) < 6:
            messagebox.showwarning("Weak Password", "Password must be at least 6 characters long.")
            return

        # Verify current password
        user_data = self.db.get_user_by_id(self.user.user_id)
        if not user_data:
            messagebox.showerror("Error", "User not found.")
            return

        # Validate current password
        from werkzeug.security import check_password_hash
        if not check_password_hash(user_data[2], current):
            messagebox.showerror("Error", "Current password is incorrect.")
            return

        # Change password
        try:
            self.db.change_password(self.user.user_id, new)
            messagebox.showinfo("Success", "Password changed successfully!")
            
            # Clear fields
            self.current_password.clear()
            self.new_password.clear()
            self.confirm_password.clear()
            
            self.go_back()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to change password: {e}")

    def go_back(self):
        """Navigate back to appropriate dashboard"""
        if self.user:
            if self.user.is_student():
                self.switch_page("dashboard", self.user)
            elif self.user.is_teacher():
                self.switch_page("teacher_dashboard", self.user)
            elif self.user.role == "admin":
                self.switch_page("admin_dashboard", self.user)
            else:
                self.switch_page("home")
        else:
            self.switch_page("login")