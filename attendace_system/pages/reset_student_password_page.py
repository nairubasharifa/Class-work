import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from models.user import User
from styles import HoverButton, BG_PURPLE, BG_BLUE, TITLE_FONT, LABEL_FONT, LABEL_TEXT, ENTRY_FONT, create_scrollable_frame, PlaceholderEntry

class ResetStudentPasswordPage(tk.Frame):
    def __init__(self, master, switch_page, user: User = None, db: Database = None):
        super().__init__(master, bg=BG_PURPLE)
        self.switch_page = switch_page
        self.user = user
        self.db = db
        # placement handled by main app
        self.create_widgets()

    def create_widgets(self):
        # Create scrollable frame
        canvas, scrollbar, scrollable_frame = create_scrollable_frame(self, BG_PURPLE)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Top frame for navigation
        top_frame = tk.Frame(scrollable_frame.center, bg=BG_PURPLE)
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

        # Center container (use helper's center frame)
        center_frame = scrollable_frame.center
        center_frame.config(bg=BG_PURPLE)
        center_frame.pack(expand=True, pady=20)

        # Title
        tk.Label(
            center_frame,
            text="Reset Student Password",
            font=TITLE_FONT,
            bg=BG_PURPLE,
            fg=LABEL_TEXT
        ).pack(pady=10)

        # Instructions
        tk.Label(
            center_frame,
            text="Select a student and set a new password for them",
            font=LABEL_FONT,
            bg=BG_PURPLE,
            fg=LABEL_TEXT
        ).pack(pady=10)

        # Student selection frame
        selection_frame = tk.Frame(center_frame, bg=BG_PURPLE)
        selection_frame.pack(pady=15)

        tk.Label(selection_frame, text="Select Student:", font=LABEL_FONT, bg=BG_PURPLE, fg=LABEL_TEXT).pack(pady=(0,5), anchor='center')
        
        # Get all students
        students = self.db.get_students() if self.db else []
        student_names = [f"{s[1]} ({s[2]})" for s in students]  # name (reg_no)
        self.student_dict = {f"{s[1]} ({s[2]})": s for s in students}
        
        self.student_combo = ttk.Combobox(
            selection_frame, 
            values=student_names, 
            font=ENTRY_FONT, 
            width=35, 
            state="readonly"
        )
        self.student_combo.pack(pady=5, ipady=5)

        # Password frame
        password_frame = tk.Frame(center_frame, bg=BG_PURPLE)
        password_frame.pack(pady=15)

        tk.Label(password_frame, text="New Password:", font=LABEL_FONT, bg=BG_PURPLE, fg=LABEL_TEXT).pack(pady=(0,5), anchor='center')
        self.new_password = PlaceholderEntry(password_frame, placeholder="New Password", show='*', font=ENTRY_FONT, width=35)
        self.new_password.pack(pady=5, ipady=5)

        tk.Label(password_frame, text="Confirm Password:", font=LABEL_FONT, bg=BG_PURPLE, fg=LABEL_TEXT).pack(pady=(15,5), anchor='center')
        self.confirm_password = PlaceholderEntry(password_frame, placeholder="Confirm Password", show='*', font=ENTRY_FONT, width=35)
        self.confirm_password.pack(pady=5, ipady=5)

        # View Student Info Button
        view_btn = HoverButton(
            center_frame,
            text="View Student Login Info",
            bg="#FF8C42",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#E67E22",
            command=self.view_student_info
        )
        view_btn.pack(pady=15, ipadx=20, ipady=8)

        # Reset button
        reset_btn = HoverButton(
            center_frame,
            text="Reset Password",
            bg="#2ECC71",
            fg="white",
            font=("Helvetica", 14, "bold"),
            activebackground="#27AE60",
            command=self.reset_password
        )
        reset_btn.pack(pady=10, ipadx=25, ipady=12)

        # Back button
        back_btn = HoverButton(
            center_frame,
            text="Back to Dashboard",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#357ABD",
            command=lambda: self.switch_page("teacher_dashboard", self.user)
        )
        back_btn.pack(pady=10, ipadx=20, ipady=8)

    def view_student_info(self):
        """Display student login information"""
        selected = self.student_combo.get()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a student first.")
            return

        student = self.student_dict[selected]
        student_id, name, reg_no, email, user_id = student

        # Get user info
        user_data = self.db.get_user_by_id(user_id)
        if not user_data:
            messagebox.showerror("Error", "User data not found.")
            return

        username = user_data[1]

        info_text = f"Student: {name}\n"
        info_text += f"Registration Number: {reg_no}\n"
        info_text += f"Email: {email if email else 'Not set'}\n"
        info_text += f"Username: {username}\n\n"
        info_text += "Student can login using:\n"
        info_text += f"• Username: {username}\n"
        if email:
            info_text += f"• Email: {email}"

        messagebox.showinfo("Student Login Information", info_text)

    def reset_password(self):
        """Reset the selected student's password"""
        selected = self.student_combo.get()
        new_pass = self.new_password.get_value().strip()
        confirm_pass = self.confirm_password.get_value().strip()

        if not selected:
            messagebox.showwarning("No Selection", "Please select a student.")
            return

        if not new_pass or not confirm_pass:
            messagebox.showwarning("Input Error", "Please enter and confirm the new password.")
            return

        if new_pass != confirm_pass:
            messagebox.showerror("Error", "Passwords do not match.")
            return

        if len(new_pass) < 6:
            messagebox.showwarning("Weak Password", "Password must be at least 6 characters long.")
            return

        student = self.student_dict[selected]
        student_id = student[0]
        student_name = student[1]

        try:
            success = self.db.reset_student_password(student_id, new_pass)
            if success:
                messagebox.showinfo("Success", f"Password reset successfully for {student_name}!")
                
                # Clear fields
                self.student_combo.set('')
                self.new_password.clear()
                self.confirm_password.clear()
            else:
                messagebox.showerror("Error", "Failed to reset password.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to reset password: {e}")