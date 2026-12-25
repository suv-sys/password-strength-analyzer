
import tkinter as tk
from tkinter import ttk
import re

from password_analyzer import analyze_password


# ==========================================
# DARK THEME COLORS
# ==========================================

BG = "#101827"
CARD = "#1B2738"
INPUT_BG = "#253348"
PRIMARY = "#7867F5"
ACCENT = "#38BDF8"
WHITE = "#F1F5F9"
MUTED = "#94A3B8"
GREEN = "#22C55E"
YELLOW = "#FACC15"
RED = "#F87171"


class PasswordAnalyzerGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Password Strength Analyzer")
        self.root.geometry("850x850")
        self.root.minsize(650, 600)
        self.root.configure(bg=BG)

        self.password_visible = False

        self.create_scrollable_window()
        self.create_widgets()

    # ==========================================
    # SCROLLABLE WINDOW
    # ==========================================

    def create_scrollable_window(self):

        container = tk.Frame(self.root, bg=BG)
        container.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(
            container,
            bg=BG,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            container,
            orient="vertical",
            command=self.canvas.yview
        )

        self.canvas.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.main_frame = tk.Frame(
            self.canvas,
            bg=BG
        )

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.main_frame,
            anchor="nw"
        )

        self.main_frame.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.resize_canvas_content
        )

        # Mouse wheel scrolling on Windows
        self.canvas.bind_all(
            "<MouseWheel>",
            self.on_mousewheel
        )

    def update_scroll_region(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_canvas_content(self, event):

        self.canvas.itemconfig(
            self.canvas_window,
            width=event.width
        )

    def on_mousewheel(self, event):

        self.canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    # ==========================================
    # CREATE GUI ELEMENTS
    # ==========================================

    def create_widgets(self):

        # Main heading
        heading = tk.Label(
            self.main_frame,
            text="PASSWORD STRENGTH ANALYZER",
            font=("Arial", 22, "bold"),
            bg=BG,
            fg=WHITE
        )
        heading.pack(pady=(20, 5))

        subtitle = tk.Label(
            self.main_frame,
            text="Evaluate your password security",
            font=("Arial", 11),
            bg=BG,
            fg=MUTED
        )
        subtitle.pack(pady=(0, 15))

        # --------------------------------------
        # PASSWORD INPUT CARD
        # --------------------------------------

        input_card = tk.Frame(
            self.main_frame,
            bg=CARD,
            padx=20,
            pady=18
        )
        input_card.pack(
            fill="x",
            padx=25,
            pady=5
        )

        tk.Label(
            input_card,
            text="Enter your password",
            font=("Arial", 12, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(anchor="w", pady=(0, 10))

        # Password entry
        entry_frame = tk.Frame(
            input_card,
            bg=INPUT_BG
        )
        entry_frame.pack(
            fill="x",
            pady=(0, 15)
        )

        self.password_entry = tk.Entry(
            entry_frame,
            font=("Arial", 12),
            bg=INPUT_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            show="*"
        )

        self.password_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=9,
            padx=12
        )

        self.show_button = tk.Button(
            entry_frame,
            text="Show",
            command=self.toggle_password,
            bg=INPUT_BG,
            fg=ACCENT,
            activebackground=INPUT_BG,
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2"
        )

        self.show_button.pack(
            side="right",
            padx=12
        )

        # Analyze and Clear buttons
        button_frame = tk.Frame(
            input_card,
            bg=CARD
        )
        button_frame.pack(fill="x")

        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)

        analyze_button = tk.Button(
            button_frame,
            text="Analyze Password",
            command=self.analyze,
            font=("Arial", 11, "bold"),
            bg=PRIMARY,
            fg=WHITE,
            activebackground="#6554E8",
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            pady=11
        )

        analyze_button.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(0, 6)
        )

        clear_button = tk.Button(
            button_frame,
            text="Clear",
            command=self.clear,
            font=("Arial", 11, "bold"),
            bg=INPUT_BG,
            fg=WHITE,
            activebackground="#34445B",
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            pady=11
        )

        clear_button.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=(6, 0)
        )

        # --------------------------------------
        # SECURITY ANALYSIS CARD
        # --------------------------------------

        result_card = tk.Frame(
            self.main_frame,
            bg=CARD,
            padx=20,
            pady=18
        )

        result_card.pack(
            fill="x",
            padx=25,
            pady=12
        )

        tk.Label(
            result_card,
            text="SECURITY ANALYSIS",
            font=("Arial", 12, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(
            anchor="w",
            pady=(0, 15)
        )

        # Strength result
        self.strength_label = tk.Label(
            result_card,
            text="NOT ANALYZED",
            font=("Arial", 17, "bold"),
            bg=CARD,
            fg=MUTED
        )

        self.strength_label.pack(anchor="w")

        # Score
        self.score_label = tk.Label(
            result_card,
            text="Score: 0/6",
            font=("Arial", 10),
            bg=CARD,
            fg=MUTED
        )

        self.score_label.pack(
            anchor="w",
            pady=(7, 10)
        )

        # Progress bar
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Custom.Horizontal.TProgressbar",
            troughcolor=INPUT_BG,
            background=PRIMARY,
            thickness=14,
            bordercolor=INPUT_BG,
            lightcolor=PRIMARY,
            darkcolor=PRIMARY
        )

        self.progress = ttk.Progressbar(
            result_card,
            style="Custom.Horizontal.TProgressbar",
            orient="horizontal",
            mode="determinate",
            maximum=6
        )

        self.progress.pack(
            fill="x",
            pady=(0, 20)
        )

        # --------------------------------------
        # PASSWORD REQUIREMENTS
        # --------------------------------------

        tk.Label(
            result_card,
            text="PASSWORD REQUIREMENTS",
            font=("Arial", 11, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(
            anchor="w",
            pady=(0, 10)
        )

        self.requirements = [

            (
                "At least 8 characters",
                lambda p: len(p) >= 8
            ),

            (
                "Recommended: 12 or more characters",
                lambda p: len(p) >= 12
            ),

            (
                "At least one uppercase letter",
                lambda p: bool(re.search(r"[A-Z]", p))
            ),

            (
                "At least one lowercase letter",
                lambda p: bool(re.search(r"[a-z]", p))
            ),

            (
                "At least one number",
                lambda p: bool(re.search(r"[0-9]", p))
            ),

            (
                "At least one special character",
                lambda p: bool(re.search(r"[^A-Za-z0-9]", p))
            )
        ]

        self.requirement_labels = []

        for description, check in self.requirements:

            label = tk.Label(
                result_card,
                text="○  " + description,
                font=("Arial", 10),
                bg=CARD,
                fg=MUTED
            )

            label.pack(
                anchor="w",
                pady=3
            )

            self.requirement_labels.append(label)

        # --------------------------------------
        # SECURITY SUGGESTIONS
        # --------------------------------------

        tk.Label(
            result_card,
            text="SECURITY SUGGESTIONS",
            font=("Arial", 11, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(
            anchor="w",
            pady=(18, 8)
        )

        self.suggestions_text = tk.Text(
            result_card,
            height=5,
            font=("Arial", 10),
            bg=INPUT_BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            wrap="word",
            padx=10,
            pady=10
        )

        self.suggestions_text.pack(
            fill="x",
            pady=(0, 5)
        )

        self.suggestions_text.insert(
            tk.END,
            "Your security suggestions will appear here."
        )

        self.suggestions_text.config(
            state="disabled"
        )

        # Enter key shortcut
        self.password_entry.bind(
            "<Return>",
            lambda event: self.analyze()
        )

    # ==========================================
    # SHOW / HIDE PASSWORD
    # ==========================================

    def toggle_password(self):

        self.password_visible = not self.password_visible

        if self.password_visible:

            self.password_entry.config(show="")
            self.show_button.config(text="Hide")

        else:

            self.password_entry.config(show="*")
            self.show_button.config(text="Show")

    # ==========================================
    # ANALYZE PASSWORD
    # ==========================================

    def analyze(self):

        password = self.password_entry.get()

        score, strength, suggestions = analyze_password(
            password
        )

        # Strength colors
        strength_colors = {
            "WEAK": RED,
            "MEDIUM": YELLOW,
            "STRONG": GREEN,
            "INVALID": RED
        }

        result_color = strength_colors.get(
            strength,
            MUTED
        )

        # Update strength
        self.strength_label.config(
            text=strength,
            fg=result_color
        )

        # Update score
        self.score_label.config(
            text=f"Score: {score}/6"
        )

        # Update progress bar
        self.progress["value"] = score

        # Update password requirements
        for index, (description, check) in enumerate(
            self.requirements
        ):

            label = self.requirement_labels[index]

            if check(password):

                label.config(
                    text="✓  " + description,
                    fg=GREEN
                )

            else:

                label.config(
                    text="✗  " + description,
                    fg=RED
                )

        # --------------------------------------
        # DISPLAY SECURITY SUGGESTIONS
        # --------------------------------------

        self.suggestions_text.config(
            state="normal"
        )

        self.suggestions_text.delete(
            "1.0",
            tk.END
        )

        if suggestions:

            for suggestion in suggestions:

                self.suggestions_text.insert(
                    tk.END,
                    "• " + suggestion + "\n"
                )

        else:

            self.suggestions_text.insert(
                tk.END,
                "Your password meets the basic security checks!"
            )

        self.suggestions_text.config(
            state="disabled"
        )

    # ==========================================
    # CLEAR ALL FIELDS
    # ==========================================

    def clear(self):

        self.password_entry.delete(
            0,
            tk.END
        )

        self.strength_label.config(
            text="NOT ANALYZED",
            fg=MUTED
        )

        self.score_label.config(
            text="Score: 0/6"
        )

        self.progress["value"] = 0

        # Reset requirements
        for index, (description, check) in enumerate(
            self.requirements
        ):

            self.requirement_labels[index].config(
                text="○  " + description,
                fg=MUTED
            )

        # Reset suggestions
        self.suggestions_text.config(
            state="normal"
        )

        self.suggestions_text.delete(
            "1.0",
            tk.END
        )

        self.suggestions_text.insert(
            tk.END,
            "Your security suggestions will appear here."
        )

        self.suggestions_text.config(
            state="disabled"
        )

        # Hide password again
        self.password_visible = False

        self.password_entry.config(
            show="*"
        )

        self.show_button.config(
            text="Show"
        )

        self.password_entry.focus_set()

        # Return to top of window
        self.canvas.yview_moveto(0)


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()

    app = PasswordAnalyzerGUI(root)

    root.mainloop()
