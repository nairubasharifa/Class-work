import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from models.user import User
from styles import HoverButton, BG_PURPLE, BG_BLUE, TITLE_FONT, LABEL_TEXT, create_scrollable_frame

class DeleteStudentPage(tk.Frame):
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

        # Page title
        self.title_label = tk.Label(
            center,
            text="Delete Student",
            font=TITLE_FONT,
            bg=BG_PURPLE,
            fg=LABEL_TEXT
        )
        self.title_label.pack(pady=20)

        # Instructions
        tk.Label(
            center,
            text="Select a student from the list below to delete",
            font=("Segoe UI", 12),
            bg=BG_PURPLE,
            fg=LABEL_TEXT
        ).pack(pady=10)

        # Buttons frame
        self.button_frame = tk.Frame(center, bg=BG_PURPLE)
        self.button_frame.pack(pady=10)

        # Delete button
        self.delete_button = HoverButton(
            self.button_frame,
            text="Delete Selected Student",
            bg="#FF4B4B",
            fg="white",
            command=self.delete_selected_student
        )
        self.delete_button.pack(side="left", padx=10, ipadx=10, ipady=5)

        # Back button
        self.back_button = HoverButton(
            self.button_frame,
            text="Back to Dashboard",
            bg="#6A4FBF",
            fg="white",
            command=lambda: self.switch_page("teacher_dashboard", self.user)
        )
        self.back_button.pack(side="left", padx=10, ipadx=10, ipady=5)

        # Table frame for students
        self.table_frame = tk.Frame(center, bg=BG_PURPLE)
        self.table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Initialize page
        self.update_user(user)

    def update_user(self, user: User):
        """Update page after login"""
        self.user = user
        self.show_students_list()

    def show_students_list(self):
        """Populate student list table"""
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        if not self.db:
            return

        students = self.db.get_students()
        if not students:
            tk.Label(
                self.table_frame,
                text="No student records found.",
                bg=BG_PURPLE,
                fg="white",
                font=("Segoe UI", 14)
            ).pack(pady=20)
            return

        columns = ("ID", "Name", "Registration Number")
        self.tree = ttk.Treeview(
            self.table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        # Treeview styling
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=BG_BLUE,
            foreground="black",
            rowheight=28,
            fieldbackground=BG_BLUE
        )
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))

        for col in columns:
            self.tree.heading(col, text=col)
            if col == "ID":
                self.tree.column(col, width=80)
            elif col == "Registration Number":
                self.tree.column(col, width=180)
            else:
                self.tree.column(col, width=200)

        # Insert student data
        for s in students:
            student_id = s[0]
            name = s[1]
            reg_no = s[2]
            self.tree.insert("", "end", values=(student_id, name, reg_no))

        self.tree.pack(fill="both", expand=True)

    def delete_selected_student(self):
        """Delete the selected student from the database"""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("No Selection", "Please select a student to delete.")
            return

        student_data = self.tree.item(selected_item, "values")
        student_name = student_data[1]
        student_id = student_data[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete:\n\nName: {student_name}\nID: {student_id}\n\nThis will also delete all attendance records for this student."
        )
        
        if confirm:
            success = self.db.delete_student(student_name)
            if success:
                messagebox.showinfo("Deleted", f"{student_name} has been deleted successfully.")
                self.show_students_list()  # Refresh the list
            else:
                messagebox.showerror("Error", "Failed to delete student.")