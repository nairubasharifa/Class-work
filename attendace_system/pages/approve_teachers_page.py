import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from models.user import User
from styles import HoverButton, BG_PURPLE, BG_BLUE, TITLE_FONT, LABEL_FONT, LABEL_TEXT, create_scrollable_frame

class ApproveTeachersPage(tk.Frame):
    def __init__(self, master, switch_page, user: User = None, db: Database = None):
        super().__init__(master, bg=BG_PURPLE)
        self.switch_page = switch_page
        self.user = user
        self.db = db

        # Create scrollable frame
        self.canvas, self.scrollbar, self.scrollable_frame = create_scrollable_frame(self, BG_PURPLE)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        center = self.scrollable_frame.center

        # Top frame for navigation
        top_frame = tk.Frame(center, bg=BG_PURPLE)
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

        # Title
        tk.Label(
            center,
            text="Approve Teachers",
            font=TITLE_FONT,
            bg=BG_PURPLE,
            fg=LABEL_TEXT
        ).pack(pady=20)

        # Instructions
        tk.Label(
            center,
            text="Select a pending teacher and approve their access to the system",
            font=LABEL_FONT,
            bg=BG_PURPLE,
            fg=LABEL_TEXT
        ).pack(pady=10)

        # Table frame
        self.table_frame = tk.Frame(center, bg=BG_PURPLE)
        self.table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Buttons frame
        button_frame = tk.Frame(center, bg=BG_PURPLE)
        button_frame.pack(pady=15)

        # Approve button
        self.approve_btn = HoverButton(
            button_frame,
            text="Approve Selected Teacher",
            bg="#2ECC71",
            fg="white",
            font=("Helvetica", 13, "bold"),
            activebackground="#27AE60",
            command=self.approve_teacher
        )
        self.approve_btn.pack(side="left", padx=10, ipadx=20, ipady=12)

        # Refresh button
        refresh_btn = HoverButton(
            button_frame,
            text="Refresh List",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#357ABD",
            command=self.load_pending_teachers
        )
        refresh_btn.pack(side="left", padx=10, ipadx=20, ipady=10)

        # Back button
        back_btn = HoverButton(
            center,
            text="Back to Dashboard",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#357ABD",
            command=lambda: self.switch_page("admin_dashboard", self.user)
        )
        back_btn.pack(pady=10, ipadx=20, ipady=8)

        # Load pending teachers
        self.load_pending_teachers()

    def load_pending_teachers(self):
        """Load and display pending teachers"""
        # Clear table frame
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        if not self.db:
            return

        pending = self.db.get_pending_teachers()

        if not pending:
            tk.Label(
                self.table_frame,
                text="No pending teacher approvals!",
                font=("Arial", 14),
                bg=BG_PURPLE,
                fg="#2ECC71"
            ).pack(pady=50)
            return

        # Create treeview
        columns = ("ID", "Username", "Registration Date")
        self.tree = ttk.Treeview(self.table_frame, columns=columns, show="headings", selectmode="browse", height=12)

        # Style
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
        style.map("Treeview", background=[("selected", "#4A90E2")])

        # Configure columns
        self.tree.heading("ID", text="ID")
        self.tree.heading("Username", text="Username")
        self.tree.heading("Registration Date", text="Status")

        self.tree.column("ID", width=80, anchor="center")
        self.tree.column("Username", width=250, anchor="center")
        self.tree.column("Registration Date", width=250, anchor="center")

        # Insert data
        for teacher in pending:
            # teacher: (id, username, password_hash, role, approved)
            teacher_id = teacher[0]
            username = teacher[1]
            self.tree.insert("", "end", values=(teacher_id, username, "Pending Approval"))

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def approve_teacher(self):
        """Approve the selected teacher"""
        if not hasattr(self, 'tree'):
            messagebox.showwarning("No Teachers", "No pending teachers to approve.")
            return

        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a teacher to approve.")
            return

        # Get teacher ID from selection
        values = self.tree.item(selected[0], "values")
        teacher_id = values[0]
        username = values[1]

        # Confirm approval
        confirm = messagebox.askyesno(
            "Confirm Approval",
            f"Are you sure you want to approve teacher '{username}'?\n\nThey will be able to log in and manage students."
        )

        if not confirm:
            return

        try:
            self.db.approve_teacher(teacher_id)
            messagebox.showinfo("Success", f"Teacher '{username}' has been approved!")
            
            # Reload the list
            self.load_pending_teachers()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to approve teacher: {e}")