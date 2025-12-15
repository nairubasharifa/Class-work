import tkinter as tk
from tkinter import messagebox
from database import Database
from models.user import User

# Import styles
from styles import HoverButton, BG_BLUE, TITLE_FONT, LABEL_FONT, LABEL_TEXT, ENTRY_FONT, PlaceholderEntry

class LoginPage(tk.Frame):
    def __init__(self, master, switch_page, db: Database):
        super().__init__(master, bg=BG_BLUE)
        self.switch_page = switch_page
        self.db = db
        self.create_widgets()

    def create_widgets(self):
        # Create canvas and scrollbar for scrolling
        self.canvas = tk.Canvas(self, bg=BG_BLUE, highlightthickness=0)
        scrollbar = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=BG_BLUE)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas_window = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="n")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        # Pack canvas and scrollbar
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bind mousewheel for scrolling
        self.canvas.bind("<Enter>", self._bind_mousewheel)
        self.canvas.bind("<Leave>", self._unbind_mousewheel)
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        # Center container for all content (vertically and horizontally centered)
        center_frame = tk.Frame(self.scrollable_frame, bg=BG_BLUE)
        center_frame.pack(expand=True, pady=50)

        # Title (centered)
        tk.Label(
            center_frame,
            text="Welcome Back!",
            font=TITLE_FONT,
            bg=BG_BLUE,
            fg=LABEL_TEXT
        ).pack(pady=(20, 10))

        # Inner frame for entries (centered)
        entry_frame = tk.Frame(center_frame, bg=BG_BLUE)
        entry_frame.pack(pady=10)

        # Username or Email label
        tk.Label(
            entry_frame,
            text="Username or Email",
            font=LABEL_FONT,
            bg=BG_BLUE,
            fg=LABEL_TEXT
        ).pack(pady=(10, 2), anchor="w")

        # Username or Email with placeholder (left-aligned)
        self.username = PlaceholderEntry(
            entry_frame,
            placeholder="Enter username or email",
            font=ENTRY_FONT,
            width=30,
            justify="left"
        )
        self.username.pack(pady=(0, 8), ipady=5)

        # Password label
        tk.Label(
            entry_frame,
            text="Password",
            font=LABEL_FONT,
            bg=BG_BLUE,
            fg=LABEL_TEXT
        ).pack(pady=(10, 2), anchor="w")

        # Password with placeholder (left-aligned)
        self.password = PlaceholderEntry(
            entry_frame,
            placeholder="Enter password",
            font=ENTRY_FONT,
            width=30,
            justify="left",
            show="*"
        )
        self.password.pack(pady=(0, 8), ipady=5)

        # Login button (centered)
        login_btn = HoverButton(
            center_frame,
            text="Login",
            bg="#2ECC71",
            fg="white",
            font=("Helvetica", 14, "bold"),
            activebackground="#27AE60",
            command=self.login
        )
        login_btn.pack(pady=20, ipadx=30, ipady=12)

        # Signup button (centered)
        signup_btn = HoverButton(
            center_frame,
            text="Create Account",
            bg="#4A90E2",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#357ABD",
            command=lambda: self.switch_page("signup")
        )
        signup_btn.pack(pady=5, ipadx=20, ipady=8)

        # Back Home button at the bottom (centered)
        home_btn = HoverButton(
            center_frame,
            text="Back Home",
            bg="#95A5A6",
            fg="white",
            font=("Helvetica", 12),
            activebackground="#7F8C8D",
            command=lambda: self.switch_page("home")
        )
        home_btn.pack(pady=(30, 20), ipadx=20, ipady=8)

    def _on_canvas_configure(self, event):
        """Center the scrollable frame in the canvas"""
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _bind_mousewheel(self, event):
        """Bind mousewheel to scroll"""
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    def _unbind_mousewheel(self, event):
        """Unbind mousewheel when leaving canvas"""
        self.canvas.unbind_all("<MouseWheel>")

    def _on_mousewheel(self, event):
        """Handle mousewheel scroll"""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def login(self):
        username_or_email = self.username.get_value().strip()
        password = self.password.get_value().strip()

        if not username_or_email or not password:
            messagebox.showwarning("Input Error", "Please enter both username/email and password.")
            return

        # Try to login with username first
        raw_user = self.db.validate_user(username_or_email, password)
        
        # If username login fails, try email login (for students)
        if not raw_user and '@' in username_or_email:
            raw_user = self.db.validate_user_by_email(username_or_email, password)
        
        if not raw_user:
            messagebox.showerror("Login Failed", "Invalid username/email or password.")
            return

        # raw_user: (id, username, password_hash, role, approved)
        user_id, username_db, _, role, approved = raw_user

        # Check if teacher account is approved
        if role.lower() == "teacher" and approved == 0:
            messagebox.showwarning("Account Pending", "Your teacher account is pending approval. Please contact an administrator.")
            return

        # Create User object (id, username, role, approved)
        user = User(user_id, username_db, role, approved)

        # Redirect based on role
        if role.lower() == "admin":
            self.switch_page("admin_dashboard", user)
        elif role.lower() == "teacher":
            self.switch_page("teacher_dashboard", user)
        elif role.lower() == "student":
            self.switch_page("dashboard", user)
        else:
            messagebox.showerror("Login Failed", "User role not recognized.")