import tkinter as tk

# =====================================
#  MODERN EYE-CATCHING COLOR PALETTE
# =====================================

# Calm Pastels - Updated for better contrast
BG_BLUE = "#E3F2FD"        # Light blue background
BG_PURPLE = "#F3E5F5"      # Light purple background
BG_PINK = "#FCE4EC"        # Light pink background
BG_MINT = "#E0F2F1"        # Light mint background
BG_PEACH = "#FFF3E0"       # Light peach background

# Vibrant Accents
ACCENT_BLUE = "#4A90E2"
ACCENT_PURPLE = "#8E44AD"
ACCENT_PINK = "#FF5E99"
ACCENT_GREEN = "#2ECC71"
ACCENT_ORANGE = "#FF8C42"

# Button Colors (Primary, Secondary & Hover)
BTN_PRIMARY = "#6A4FBF"
BTN_PRIMARY_HOVER = "#8366E3"

BTN_SECONDARY = "#4A90E2"
BTN_SECONDARY_HOVER = "#6BB2FF"

BTN_DANGER = "#E74C3C"
BTN_DANGER_HOVER = "#FF6F61"

BTN_TEXT = "#FFFFFF"
LABEL_TEXT = "#2A2A2A"

# =====================================
#  FONTS
# =====================================
TITLE_FONT = ("Segoe UI", 28, "bold")
SUBTITLE_FONT = ("Segoe UI", 18, "bold")
LABEL_FONT = ("Segoe UI", 14)
BUTTON_FONT = ("Segoe UI", 14, "bold")
ENTRY_FONT = ("Segoe UI", 13)

# =====================================
#  CUSTOM HOVER BUTTON
# =====================================
class HoverButton(tk.Button):
    def __init__(self, master, **kwargs):
        # Remove keys from kwargs to prevent duplicates
        self.default_bg = kwargs.pop("bg", BTN_PRIMARY)
        self.hover_bg = kwargs.pop("activebackground", BTN_PRIMARY_HOVER)
        self.default_fg = kwargs.pop("fg", BTN_TEXT)
        self.hover_fg = kwargs.pop("activeforeground", BTN_TEXT)
        self.font = kwargs.pop("font", BUTTON_FONT)

        super().__init__(
            master,
            bg=self.default_bg,
            fg=self.default_fg,
            relief="flat",
            bd=0,
            font=self.font,
            activeforeground=self.hover_fg,
            activebackground=self.hover_bg,
            highlightthickness=0,
            cursor="hand2",
            **kwargs
        )

        # Rounded look
        self.configure(padx=14, pady=8)

        # Bind hover events
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)

    # -------------------------------
    # Hover event handlers with smooth transition
    # -------------------------------
    def on_enter(self, event):
        self["background"] = self.hover_bg
        self["fg"] = self.hover_fg
        self["relief"] = "raised"

    def on_leave(self, event):
        self["background"] = self.default_bg
        self["fg"] = self.default_fg
        self["relief"] = "flat"



# =====================================
#  LABEL STYLING FUNCTION
# =====================================
def style_label(label):
    label.config(
        font=LABEL_FONT,
        fg=LABEL_TEXT,
        bg=label.master["bg"]
    )


# =====================================
#  TITLE + SUBTITLE HELPERS
# =====================================
def title_label(master, text):
    return tk.Label(
        master,
        text=text,
        font=TITLE_FONT,
        fg="#1A1A1A",
        bg=master["bg"]
    )


def subtitle_label(master, text):
    return tk.Label(
        master,
        text=text,
        font=SUBTITLE_FONT,
        fg="#3A3A3A",
        bg=master["bg"]
    )


# =====================================
#  ENTRY FIELD STYLING
# =====================================
def styled_entry(master, width=30):
    return tk.Entry(
        master,
        width=width,
        bg="#FFFFFF",
        fg="#000000",
        relief="flat",
        font=("Segoe UI", 13),
        highlightthickness=2,
        highlightbackground=ACCENT_BLUE,
        highlightcolor=ACCENT_PURPLE,
        bd=1
    )


# =====================================
#  SCROLLABLE FRAME HELPER
# =====================================
def create_scrollable_frame(parent, bg_color):
    """Create a scrollable frame with canvas and scrollbar"""
    canvas = tk.Canvas(parent, bg=bg_color, highlightthickness=0)
    scrollbar = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)
    # Horizontal scrollbar
    h_scrollbar = tk.Scrollbar(parent, orient="horizontal", command=canvas.xview)
    scrollable_frame = tk.Frame(canvas, bg=bg_color)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    # place scrollable_frame inside canvas
    # Create window and ensure it expands to the canvas width so centering works
    window_id = canvas.create_window((0, 0), window=scrollable_frame, anchor="n")
    canvas.configure(yscrollcommand=scrollbar.set, xscrollcommand=h_scrollbar.set)

    # Keep the embedded frame width in sync with the canvas viewport
    def _on_canvas_config(event):
        try:
            canvas.itemconfig(window_id, width=event.width)
        except Exception:
            pass

    canvas.bind("<Configure>", _on_canvas_config)

    # Enable mousewheel scrolling
    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    canvas.bind_all("<MouseWheel>", _on_mousewheel)

    # Provide a centered inner container to make content centering consistent
    center_frame = tk.Frame(scrollable_frame, bg=bg_color)
    center_frame.pack(expand=True)

    # Attach for callers to use: scrollable_frame.center
    scrollable_frame.center = center_frame
    # Also attach scrollbars for callers who want to pack/place them
    scrollable_frame.v_scrollbar = scrollbar
    scrollable_frame.h_scrollbar = h_scrollbar

    # Auto-pack horizontal scrollbar at the bottom so wide content can be scrolled
    try:
        h_scrollbar.pack(side="bottom", fill="x")
    except Exception:
        pass

    return canvas, scrollbar, scrollable_frame


# =====================================
#  Placeholder Entry
# =====================================
class PlaceholderEntry(tk.Entry):
    def __init__(self, master=None, placeholder="", font=None, width=30, justify="left", show=None, **kwargs):
        self.placeholder = placeholder
        self._show = show
        self.placeholder_color = "#9E9E9E"
        self.default_fg = kwargs.pop("fg", "#000000")
        font = font or ENTRY_FONT
        super().__init__(master, font=font, width=width, justify=justify, fg=self.placeholder_color, **kwargs)

        self.insert(0, self.placeholder)
        self._has_placeholder = True

        self.bind("<FocusIn>", self._clear_placeholder)
        self.bind("<FocusOut>", self._add_placeholder)

    def _clear_placeholder(self, _event=None):
        if self._has_placeholder:
            self.delete(0, tk.END)
            if self._show:
                # enable masking
                self.config(show=self._show)
            self.config(fg=self.default_fg)
            self._has_placeholder = False

    def _add_placeholder(self, _event=None):
        if not self.get():
            # remove masking so placeholder is visible
            self.config(show="")
            self.insert(0, self.placeholder)
            self.config(fg=self.placeholder_color)
            self._has_placeholder = True

    def get_value(self):
        val = self.get()
        if self._has_placeholder:
            return ""
        return val

    def clear(self):
        self.delete(0, tk.END)
        self._add_placeholder()
