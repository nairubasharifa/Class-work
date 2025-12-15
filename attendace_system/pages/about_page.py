import tkinter as tk
from styles import HoverButton, BG_PURPLE, TITLE_FONT, LABEL_FONT, LABEL_TEXT, create_scrollable_frame

class AboutPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_PURPLE)
        self.controller = controller
        self.create_widgets()

    def create_widgets(self):
        # Create scrollable frame
        canvas, scrollbar, scrollable_frame = create_scrollable_frame(self, BG_PURPLE)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Use centered container
        center = scrollable_frame.center

        # Inner frame for content
        content_frame = tk.Frame(center, bg=BG_PURPLE, bd=2, relief="groove", padx=20, pady=20)
        content_frame.pack(padx=30, pady=30, fill="both", expand=True)

        # Title
        tk.Label(
            content_frame,
            text="About This System",
            font=TITLE_FONT,
            bg=BG_PURPLE,
            fg=LABEL_TEXT
        ).pack(pady=(0, 20))

        # Description
        description = (
            "Welcome to the Student Attendance Monitoring System!\n\n"
            "This system is designed to simplify attendance tracking for both students and teachers.\n\n"
            "Features:\n"
            "• Teachers can add students, mark attendance, and view attendance history.\n"
            "• Students can mark themselves present and check their own attendance records.\n"
            "• A dashboard provides quick insights into overall attendance.\n\n"
            "Development:\n"
            "Built using Python with a Tkinter GUI and a local database backend, "
            "this system focuses on efficiency, usability, and reliability.\n\n"
            "We aimed to create a clean, user-friendly interface that can be used in schools or training institutions "
            "to efficiently manage student attendance while providing instant reporting and data access."
        )

        tk.Label(
            content_frame,
            text=description,
            font=LABEL_FONT,
            fg=LABEL_TEXT,
            bg=BG_PURPLE,
            justify="center",
            wraplength=700
        ).pack(pady=10)

        # Buttons frame (outside content frame)
        btn_frame = tk.Frame(center, bg=BG_PURPLE)
        btn_frame.pack(pady=10)

        btn_home = HoverButton(
            btn_frame,
            text="Back to Home",
            command=lambda: self.controller("home")
        )
        btn_home.pack(side="left", padx=10, ipadx=20, ipady=10)

        btn_start = HoverButton(
            btn_frame,
            text="Get Started",
            command=lambda: self.controller("login")
        )
        btn_start.pack(side="left", padx=10, ipadx=20, ipady=10)
