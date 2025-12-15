import tkinter as tk
from styles import HoverButton, BG_BLUE, TITLE_FONT, LABEL_TEXT, create_scrollable_frame

class DashboardPage(tk.Frame):
    def __init__(self, master, switch_page, user=None):
        super().__init__(master, bg=BG_BLUE)
        self.switch_page = switch_page
        self.user = user

        # Create scrollable frame
        self.canvas, self.scrollbar, self.scrollable_frame = create_scrollable_frame(self, BG_BLUE)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Use centered inner frame for content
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

        # Welcome text
        self.user_label = tk.Label(center, font=TITLE_FONT, bg=BG_BLUE, fg=LABEL_TEXT)
        self.user_label.pack(pady=40)

        # Buttons container
        self.buttons_frame = tk.Frame(center, bg=BG_BLUE)
        self.buttons_frame.pack(pady=10)

        self.update_user(user)

    def update_user(self, user):
        self.user = user

        # Clear buttons
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()

        if self.user and self.user.is_student():
            self.user_label.config(text=f"Welcome {self.user.username}!")

            HoverButton(
                self.buttons_frame,
                text="Mark Attendance",
                bg="#2ECC71",
                fg="white",
                font=("Helvetica", 13, "bold"),
                activebackground="#27AE60",
                command=lambda: self.switch_page("mark_attendance", self.user)
            ).pack(pady=12, ipadx=30, ipady=12)

            HoverButton(
                self.buttons_frame,
                text="View Attendance",
                bg="#4A90E2",
                fg="white",
                font=("Helvetica", 13, "bold"),
                activebackground="#357ABD",
                command=lambda: self.switch_page("view_student_attendance", self.user)
            ).pack(pady=12, ipadx=30, ipady=12)

            HoverButton(
                self.buttons_frame,
                text="Change Password",
                bg="#FF8C42",
                fg="white",
                font=("Helvetica", 13, "bold"),
                activebackground="#E67E22",
                command=lambda: self.switch_page("change_password", self.user)
            ).pack(pady=12, ipadx=30, ipady=12)
        else:
            self.user_label.config(text="Welcome!")
