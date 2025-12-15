import tkinter as tk
from styles import HoverButton, BG_BLUE, LABEL_TEXT, ACCENT_BLUE, ACCENT_GREEN


class HomePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_BLUE)
        self.controller = controller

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

        # Create a centered container frame inside scrollable area
        container = tk.Frame(self.scrollable_frame, bg=BG_BLUE)
        container.pack(expand=True, pady=30)

        # Decorative top border
        top_border = tk.Frame(container, bg=ACCENT_BLUE, height=4)
        top_border.pack(fill="x", pady=(0, 20))

        # Main title with icon-like symbol
        title_frame = tk.Frame(container, bg=BG_BLUE)
        title_frame.pack(pady=(10, 5))

        tk.Label(
            title_frame,
            text="📋",
            font=("Segoe UI", 40),
            bg=BG_BLUE
        ).pack()

        tk.Label(
            title_frame,
            text="STUDENT ATTENDANCE",
            font=("Segoe UI", 32, "bold"),
            bg=BG_BLUE,
            fg="#2A2A2A"
        ).pack()

        tk.Label(
            title_frame,
            text="MONITORING SYSTEM",
            font=("Segoe UI", 32, "bold"),
            bg=BG_BLUE,
            fg=ACCENT_BLUE
        ).pack()

        # Eye-catching taglines
        taglines = [
            "✓ Track Attendance Seamlessly",
            "✓ Real-Time Monitoring & Reports",
            "✓ Simple, Smart & Secure"
        ]

        tagline_frame = tk.Frame(container, bg=BG_BLUE)
        tagline_frame.pack(pady=(20, 10))

        for tagline in taglines:
            tk.Label(
                tagline_frame,
                text=tagline,
                font=("Segoe UI", 14),
                bg=BG_BLUE,
                fg="#555555"
            ).pack(pady=3)

        # Main tagline
        tk.Label(
            container,
            text="Empowering Education Through Efficient Attendance Management",
            font=("Segoe UI", 13, "italic"),
            bg=BG_BLUE,
            fg=ACCENT_GREEN,
            wraplength=500
        ).pack(pady=(15, 30))

        # Buttons container
        button_frame = tk.Frame(container, bg=BG_BLUE)
        button_frame.pack(pady=10)

        # Get Started button
        btn_start = HoverButton(
            button_frame,
            text="🚀 Get Started",
            bg="#2ECC71",
            fg="white",
            font=("Segoe UI", 15, "bold"),
            activebackground="#27AE60",
            command=lambda: controller("login")
        )
        btn_start.pack(pady=12, ipadx=40, ipady=16)

        # About button
        btn_about = HoverButton(
            button_frame,
            text="ℹ️ Learn More",
            bg="#4A90E2",
            fg="white",
            font=("Segoe UI", 13),
            activebackground="#357ABD",
            command=lambda: controller("about")
        )
        btn_about.pack(pady=8, ipadx=40, ipady=14)

        # Decorative bottom border
        bottom_border = tk.Frame(container, bg=ACCENT_GREEN, height=4)
        bottom_border.pack(fill="x", pady=(20, 0))

        # Footer text
        tk.Label(
            container,
            text="Making attendance tracking effortless for educators and students",
            font=("Segoe UI", 10, "italic"),
            bg=BG_BLUE,
            fg="#888888"
        ).pack(pady=(15, 20))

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