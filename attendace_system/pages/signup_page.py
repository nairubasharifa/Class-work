import tkinter as tk
from tkinter import ttk, messagebox
from database import Database

# Import styling system
from styles import (
    HoverButton,
    BG_BLUE,
    TITLE_FONT,
    LABEL_FONT,
    LABEL_TEXT,
    ENTRY_FONT,
    PlaceholderEntry
)


class SignupPage(tk.Frame):
    def __init__(self, master, switch_page, db: Database):
        super().__init__(master, bg=BG_BLUE)
        self.db = db
        self.switch_page = switch_page
        self.create_widgets()

    def create_widgets(self):
        # Top frame for home button (fixed at top, not scrollable)
        top_frame = tk.Frame(self, bg=BG_BLUE)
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

        # Create scrollable canvas for the form content
        self.canvas = tk.Canvas(self, bg=BG_BLUE, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=BG_BLUE)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas_window = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="n")

        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        # Pack scrollbar and canvas
        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        # Bind mouse wheel for scrolling
        self.canvas.bind("<Enter>", self._bind_mousewheel)
        self.canvas.bind("<Leave>", self._unbind_mousewheel)

        # Update canvas window width when canvas resizes
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        # Form content inside scrollable frame
        tk.Label(
            self.scrollable_frame,
            text="Create Account",
            font=TITLE_FONT,
            bg=BG_BLUE,
            fg=LABEL_TEXT
        ).pack(pady=20)

        # Username label
        tk.Label(
            self.scrollable_frame,
            text="Username",
            font=LABEL_FONT,
            bg=BG_BLUE,
            fg=LABEL_TEXT
        ).pack(pady=(10, 2), anchor="w", padx=50)

        # Username with placeholder (left-aligned)
        self.username = PlaceholderEntry(
            self.scrollable_frame,
            placeholder="Enter username",
            font=ENTRY_FONT,
            width=30,
            justify="left"
        )
        self.username.pack(pady=(0, 8), ipady=5)

        # Email label
        tk.Label(
            self.scrollable_frame,
            text="Email",
            font=LABEL_FONT,
            bg=BG_BLUE,
            fg=LABEL_TEXT
        ).pack(pady=(10, 2), anchor="w", padx=50)

        # Email with placeholder (left-aligned)
        self.email = PlaceholderEntry(
            self.scrollable_frame,
            placeholder="Enter email",
            font=ENTRY_FONT,
            width=30,
            justify="left"
        )
        self.email.pack(pady=(0, 8), ipady=5)

        # Registration Number label
        tk.Label(
            self.scrollable_frame,
            text="Registration Number",
            font=LABEL_FONT,
            bg=BG_BLUE,
            fg=LABEL_TEXT
        ).pack(pady=(10, 2), anchor="w", padx=50)

        # Registration Number with placeholder (left-aligned)
        self.reg_no = PlaceholderEntry(
            self.scrollable_frame,
            placeholder="Enter registration number",
            font=ENTRY_FONT,
            width=30,
            justify="left"
        )
        self.reg_no.pack(pady=(0, 8), ipady=5)

        # Password label
        tk.Label(
            self.scrollable_frame,
            text="Password",
            font=LABEL_FONT,
            bg=BG_BLUE,
            fg=LABEL_TEXT
        ).pack(pady=(10, 2), anchor="w", padx=50)

        # Password with placeholder (left-aligned)
        self.password = PlaceholderEntry(
            self.scrollable_frame,
            placeholder="Enter password",
            font=ENTRY_FONT,
            width=30,
            justify="left",
            show="*"
        )
        self.password.pack(pady=(0, 8), ipady=5)

        # Confirm Password label
        tk.Label(
            self.scrollable_frame,
            text="Confirm Password",
            font=LABEL_FONT,
            bg=BG_BLUE,
            fg=LABEL_TEXT
        ).pack(pady=(10, 2), anchor="w", padx=50)

        # Confirm Password with placeholder (left-aligned)
        self.confirm = PlaceholderEntry(
            self.scrollable_frame,
            placeholder="Confirm password",
            font=ENTRY_FONT,
            width=30,
            justify="left",
            show="*"
        )
        self.confirm.pack(pady=(0, 8), ipady=5)

        # Role label
        tk.Label(self.scrollable_frame, text="Select Role", font=LABEL_FONT, bg=BG_BLUE, fg=LABEL_TEXT)\
            .pack(pady=(10, 2), anchor="w", padx=50)
        self.role = ttk.Combobox(self.scrollable_frame, values=["teacher", "student"], font=ENTRY_FONT, width=28, state="readonly")
        self.role.pack(pady=5, ipady=5)

        # Register Button
        register_btn = HoverButton(
            self.scrollable_frame,
            text="Register",
            bg="#2ECC71",
            fg="white",
            font=("Helvetica", 14, "bold"),
            activebackground="#27AE60",
            command=self.register
        )
        register_btn.pack(pady=15, ipadx=25, ipady=12)

        # Back Button
        back_btn = HoverButton(
            self.scrollable_frame,
            text="Back to Login",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#357ABD",
            command=lambda: self.switch_page("login")
        )
        back_btn.pack(pady=5, ipadx=20, ipady=8)

        # Add some bottom padding
        tk.Frame(self.scrollable_frame, height=20, bg=BG_BLUE).pack()

    def _on_canvas_configure(self, event):
        """Center the scrollable frame in the canvas"""
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _bind_mousewheel(self, event):
        """Bind mousewheel to scroll"""
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel_linux)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel_linux)

    def _unbind_mousewheel(self, event):
        """Unbind mousewheel when leaving canvas"""
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")

    def _on_mousewheel(self, event):
        """Handle mousewheel scroll (Windows/MacOS)"""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _on_mousewheel_linux(self, event):
        """Handle mousewheel scroll (Linux)"""
        if event.num == 4:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(1, "units")

    def register(self):
        username = self.username.get_value().strip()
        email = self.email.get_value().strip()
        reg_no = self.reg_no.get_value().strip()
        password = self.password.get_value().strip()
        confirm = self.confirm.get_value().strip()
        role = self.role.get().strip()

        if not username or not password or not role:
            messagebox.showwarning("Warning", "Username, password, and role are required.")
            return
        
        if role == "student" and (not email or not reg_no):
            messagebox.showwarning("Warning", "Email and Registration Number are required for students.")
            return
        
        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match.")
            return

        try:
            # Students are auto-approved, teachers need admin approval
            if role == "student":
                approved = True
                user_id = self.db.add_user(username, password, role, approved=approved)
                self.db.add_student(name=username, reg_no=reg_no, email=email, user_id=user_id)
                messagebox.showinfo("Success", "Student account created successfully! You can now log in.")
            elif role == "teacher":
                approved = False  # Teachers need admin approval
                user_id = self.db.add_user(username, password, role, approved=approved)
                messagebox.showinfo(
                    "Registration Pending", 
                    "Teacher account created successfully!\n\nYour account is pending approval by an administrator.\nYou will be able to log in once approved."
                )

            # Clear fields
            self.username.clear()
            self.email.clear()
            self.reg_no.clear()
            self.password.clear()
            self.confirm.clear()
            self.role.set('')

            self.switch_page("login")

        except Exception as e:
            messagebox.showerror("Error", f"Registration failed. Username, email, or registration number may already exist.\n{e}")
