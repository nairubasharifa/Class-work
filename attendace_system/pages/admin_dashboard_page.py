import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from models.user import User
from styles import HoverButton, BG_PURPLE, BG_BLUE, TITLE_FONT, LABEL_FONT, LABEL_TEXT, create_scrollable_frame

class AdminDashboardPage(tk.Frame):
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

        # Center container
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
        self.title_label = tk.Label(center, font=TITLE_FONT, bg=BG_PURPLE, fg=LABEL_TEXT)
        self.title_label.pack(pady=20)

        # Info label
        tk.Label(
            center,
            text="Manage teacher approvals and system settings",
            font=LABEL_FONT,
            bg=BG_PURPLE,
            fg=LABEL_TEXT
        ).pack(pady=10)

        # Buttons frame
        self.button_frame = tk.Frame(center, bg=BG_PURPLE)
        self.button_frame.pack(pady=20)

        # Approve Teachers button
        self.approve_teachers_button = HoverButton(
            self.button_frame,
            text="Approve Teachers",
            bg="#2ECC71",
            fg="white",
            font=("Helvetica", 13, "bold"),
            activebackground="#27AE60",
            command=lambda: self.switch_page("approve_teachers", self.user)
        )
        self.approve_teachers_button.pack(side="left", padx=10, ipadx=20, ipady=12)

        # View All Teachers button
        self.view_teachers_button = HoverButton(
            self.button_frame,
            text="View All Teachers",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 13, "bold"),
            activebackground="#357ABD",
            command=self.view_all_teachers
        )
        self.view_teachers_button.pack(side="left", padx=10, ipadx=20, ipady=12)

        # Change Password button
        self.change_password_button = HoverButton(
            self.button_frame,
            text="Change Password",
            bg="#8E44AD",
            fg="white",
            font=("Helvetica", 13, "bold"),
            activebackground="#9B59B6",
            command=lambda: self.switch_page("change_password", self.user)
        )
        self.change_password_button.pack(side="left", padx=10, ipadx=20, ipady=12)

        # Statistics frame
        self.stats_frame = tk.Frame(center, bg=BG_PURPLE)
        self.stats_frame.pack(pady=20, fill="both", expand=True, padx=20)

        # Initialize dashboard
        self.update_user(user)

    def update_user(self, user: User):
        """Update dashboard after login"""
        self.user = user
        if self.user:
            self.title_label.config(text=f"Admin Dashboard - Welcome {self.user.username}")
        else:
            self.title_label.config(text="Admin Dashboard")
        
        self.show_statistics()

    def show_statistics(self):
        """Display system statistics"""
        for widget in self.stats_frame.winfo_children():
            widget.destroy()

        if not self.db:
            return

        # Get statistics
        pending_teachers = self.db.get_pending_teachers()
        all_teachers = self.db.get_all_teachers()
        all_students = self.db.get_students()

        # Create statistics cards
        stats_container = tk.Frame(self.stats_frame, bg=BG_PURPLE)
        stats_container.pack(pady=20)

        # Pending Teachers Card
        pending_card = tk.Frame(stats_container, bg="#FFE1C9", relief="raised", bd=2)
        pending_card.pack(side="left", padx=15, pady=10, ipadx=20, ipady=15)
        
        tk.Label(
            pending_card,
            text="Pending Teachers",
            font=("Segoe UI", 14, "bold"),
            bg="#FFE1C9",
            fg="#2A2A2A"
        ).pack(pady=5)
        
        tk.Label(
            pending_card,
            text=str(len(pending_teachers)),
            font=("Segoe UI", 36, "bold"),
            bg="#FFE1C9",
            fg="#FF8C42"
        ).pack(pady=5)

        # Total Teachers Card
        teachers_card = tk.Frame(stats_container, bg="#E0F2F1", relief="raised", bd=2)
        teachers_card.pack(side="left", padx=15, pady=10, ipadx=20, ipady=15)
        
        tk.Label(
            teachers_card,
            text="Total Teachers",
            font=("Segoe UI", 14, "bold"),
            bg="#E0F2F1",
            fg="#2A2A2A"
        ).pack(pady=5)
        
        tk.Label(
            teachers_card,
            text=str(len(all_teachers)),
            font=("Segoe UI", 36, "bold"),
            bg="#E0F2F1",
            fg="#2ECC71"
        ).pack(pady=5)

        # Total Students Card
        students_card = tk.Frame(stats_container, bg="#E3F2FD", relief="raised", bd=2)
        students_card.pack(side="left", padx=15, pady=10, ipadx=20, ipady=15)
        
        tk.Label(
            students_card,
            text="Total Students",
            font=("Segoe UI", 14, "bold"),
            bg="#E3F2FD",
            fg="#2A2A2A"
        ).pack(pady=5)
        
        tk.Label(
            students_card,
            text=str(len(all_students)),
            font=("Segoe UI", 36, "bold"),
            bg="#E3F2FD",
            fg="#4A90E2"
        ).pack(pady=5)

    def view_all_teachers(self):
        """Display all teachers in a popup"""
        teachers = self.db.get_all_teachers()
        
        if not teachers:
            messagebox.showinfo("Teachers", "No teachers registered yet.")
            return

        # Create popup window
        popup = tk.Toplevel(self)
        popup.title("All Teachers")
        popup.geometry("600x400")
        popup.config(bg=BG_PURPLE)

        tk.Label(
            popup,
            text="All Teachers",
            font=("Arial", 16, "bold"),
            bg=BG_PURPLE,
            fg=LABEL_TEXT
        ).pack(pady=10)

        # Treeview for teachers
        columns = ("Username", "Status")
        tree = ttk.Treeview(popup, columns=columns, show="headings", height=15)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#FFFFFF",
            foreground="#2A2A2A",
            rowheight=30,
            fieldbackground="#FFFFFF",
            font=("Arial", 10)
        )
        style.configure("Treeview.Heading", font=("Arial", 11, "bold"), background="#4A90E2", foreground="white")

        tree.heading("Username", text="Username")
        tree.heading("Status", text="Status")
        tree.column("Username", width=250, anchor="center")
        tree.column("Status", width=250, anchor="center")

        for teacher in teachers:
            # teacher: (id, username, password_hash, role, approved)
            username = teacher[1]
            status = "Approved" if teacher[4] == 1 else "Pending Approval"
            tree.insert("", "end", values=(username, status))

        tree.pack(fill="both", expand=True, padx=10, pady=10)

        # Close button
        HoverButton(
            popup,
            text="Close",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 11),
            activebackground="#357ABD",
            command=popup.destroy
        ).pack(pady=10, ipadx=20, ipady=8)