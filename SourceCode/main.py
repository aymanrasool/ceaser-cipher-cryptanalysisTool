"""Caesar Cipher Cryptanalysis Tool - graphical interface (Tkinter)."""
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import caesar


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Caesar Cipher Cryptanalysis Tool")
        self.geometry("1180x820")
        self.minsize(920, 680)
        self.configure(bg="#090e1b")
        self._set_styles()

        self._build_header()

        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True, padx=22, pady=(10, 14))
        self._build_cipher_tab()
        self._build_attack_tab()
        self._build_freq_tab()

        self.status = tk.StringVar(value="Ready. Educational tool only - Caesar cipher is NOT secure.")
        status = tk.Frame(self, bg="#0f1526", height=44, highlightthickness=0)
        status.pack(fill="x", side="bottom")
        status.pack_propagate(False)
        tk.Frame(status, bg="#7c8cff", width=4).pack(side="left", fill="y")
        tk.Label(status, text="SYSTEM",
                 bg="#0f1526", fg="#9da9ff",
                 font=("Segoe UI", 8, "bold")).pack(side="left", padx=(18, 10))
        tk.Label(status, textvariable=self.status, bg="#0f1526", fg="#9aa5b7",
                 font=("Segoe UI", 9)).pack(side="left")

    def _build_header(self):
        header = tk.Frame(self, bg="#090e1b", height=82)
        header.pack(fill="x")
        header.pack_propagate(False)

        mark = tk.Canvas(header, width=50, height=50, bg="#090e1b",
                         highlightthickness=0)
        mark.place(x=24, y=16)
        mark.create_oval(3, 3, 47, 47, fill="#1b2341", outline="#8796ff", width=2)
        mark.create_oval(10, 10, 40, 40, fill="#151c33", outline="#37446e", width=1)
        mark.create_text(25, 25, text="C", fill="#f4f6ff",
                         font=("Segoe UI", 18, "bold"))

        tk.Label(header, text="CAESAR LAB",
                 bg="#090e1b", fg="#f7f8ff",
                 font=("Segoe UI", 18, "bold")).place(x=86, y=18)
        tk.Label(header, text="CRYPTANALYSIS WORKSPACE",
                 bg="#090e1b", fg="#7e89a5",
                 font=("Segoe UI", 8, "bold")).place(x=87, y=46)

        badge = tk.Frame(header, bg="#151d32", highlightthickness=1,
                         highlightbackground="#27324f")
        badge.place(relx=1.0, x=-150, y=20)
        tk.Label(badge, text="26",
                 bg="#151d32", fg="#9da9ff",
                 font=("Segoe UI", 14, "bold"), padx=10, pady=7).pack(side="left")
        tk.Label(badge, text="POSSIBLE\nSHIFTS",
                 bg="#151d32", fg="#9aa5b7",
                 justify="left", font=("Segoe UI", 7, "bold"),
                 padx=10).pack(side="left")

    def _set_styles(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("TFrame", background="#101627")
        style.configure("Card.TFrame", background="#151b2d")
        style.configure("TNotebook", background="#090e1b", borderwidth=0)
        style.configure("TNotebook.Tab",
                        padding=(28, 13),
                        font=("Segoe UI", 9, "bold"),
                        background="#11172a",
                        foreground="#8792aa",
                        borderwidth=1,
                        relief="flat")
        style.map("TNotebook.Tab",
                  background=[("selected", "#1d2646"), ("active", "#171f38")],
                  foreground=[("selected", "#ffffff"), ("active", "#cbd2e4")],
                  bordercolor=[("selected", "#8796ff")])
        style.configure("TButton",
                        padding=(12, 8),
                        font=("Segoe UI", 9, "bold"),
                        background="#1b2340",
                        foreground="#e2e6f1",
                        borderwidth=1,
                        bordercolor="#303a61",
                        relief="flat")
        style.map("TButton",
                  background=[("active", "#252f52"), ("pressed", "#151c33")],
                  bordercolor=[("active", "#8796ff")])
        style.configure("Primary.TButton",
                        background="#8796ff",
                        foreground="#0b1020",
                        padding=(14, 9),
                        borderwidth=1,
                        relief="flat")
        style.map("Primary.TButton",
                  background=[("active", "#a0acff"), ("pressed", "#6f7fe8")])
        style.configure("Treeview",
                        background="#151b2d",
                        fieldbackground="#151b2d",
                        foreground="#dde3ef",
                        rowheight=30,
                        font=("Segoe UI", 9))
        style.configure("Treeview.Heading",
                        background="#202844",
                        foreground="#a1aac0",
                        font=("Segoe UI", 9, "bold"))
        style.configure("TEntry",
                        fieldbackground="#1d2540",
                        foreground="#f7f8ff",
                        bordercolor="#303a61",
                        lightcolor="#303a61",
                        darkcolor="#303a61",
                        padding=8)

    def _text_box(self, parent, label, height):
        tk.Label(parent, text=label.upper(),
                 bg="#151b2d", fg="#919bb3",
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=14, pady=(12, 7))
        outer = tk.Frame(parent, bg="#f4f6fb", bd=0,
                         highlightthickness=1, highlightbackground="#dfe4f2")
        outer.pack(fill="both", expand=True, padx=14, pady=(0, 14))
        box = tk.Text(outer, height=height, wrap="word",
                      font=("Consolas", 11),
                      bg="#f9fafc", fg="#252c42",
                      insertbackground="#6979e8",
                      selectbackground="#cfd5ff",
                      relief="flat", bd=0,
                      padx=14, pady=12,
                      highlightthickness=1,
                      highlightbackground="#dfe4f2",
                      highlightcolor="#8796ff")
        box.pack(fill="both", expand=True)
        return box

    def _build_cipher_tab(self):
        frame = ttk.Frame(self.tabs, style="TFrame")
        self.tabs.add(frame, text="Encrypt / Decrypt")

        shell = tk.Frame(frame, bg="#101627")
        shell.pack(fill="both", expand=True, padx=4, pady=4)

        toolbar = tk.Frame(shell, bg="#151b2d", height=68,
                           bd=0, relief="flat",
                           highlightthickness=1, highlightbackground="#27324f")
        toolbar.pack(fill="x", pady=(0, 10))
        toolbar.pack_propagate(False)
        tk.Frame(toolbar, bg="#8796ff", width=3).pack(side="left", fill="y", padx=(0, 14))
        tk.Label(toolbar, text="WORKFLOW",
                 bg="#151b2d", fg="#919bb3",
                 font=("Segoe UI", 8, "bold")).pack(side="left", padx=(14, 14))
        self.key_var = tk.StringVar(value="3")
        tk.Label(toolbar, text="SHIFT",
                 bg="#151b2d", fg="#919bb3",
                 font=("Segoe UI", 8, "bold")).pack(side="left")
        key_entry = ttk.Entry(toolbar, textvariable=self.key_var, width=4,
                              justify="center", font=("Segoe UI", 11, "bold"))
        key_entry.pack(side="left", padx=(8, 14), pady=13)
        for label, command, style in [
            ("Encrypt", lambda: self.run_cipher("encrypt"), "Primary"),
            ("Decrypt", lambda: self.run_cipher("decrypt"), "Primary"),
            ("Open file...", self.open_file, ""),
            ("Save output...", self.save_output, ""),
            ("Send to attack", self.send_to_attack, ""),
            ("Clear", self.clear, ""),
        ]:
            button_style = f"{style}.TButton" if style else "TButton"
            ttk.Button(toolbar, text=label, style=button_style,
                       command=command).pack(side="left", padx=3, pady=12)

        body = tk.Frame(shell, bg="#101627")
        body.pack(fill="both", expand=True)
        left = tk.Frame(body, bg="#151b2d", highlightthickness=1,
                        highlightbackground="#27324f", bd=0, relief="flat")
        left.pack(side="left", fill="both", expand=True, padx=(0, 5))
        right = tk.Frame(body, bg="#151b2d", highlightthickness=1,
                         highlightbackground="#27324f", bd=0, relief="flat")
        right.pack(side="right", fill="both", expand=True, padx=(5, 0))

        self.input_box = self._text_box(left, "Input message", 8)
        self.output_box = self._text_box(right, "Output", 8)
        self.steps_box = self._text_box(left, "Intermediate steps", 7)

    def _build_attack_tab(self):
        frame = ttk.Frame(self.tabs, style="TFrame")
        self.tabs.add(frame, text="Brute Force (26 shifts)")
        shell = tk.Frame(frame, bg="#101627")
        shell.pack(fill="both", expand=True, padx=4, pady=4)
        card = tk.Frame(shell, bg="#151b2d", highlightthickness=1,
                        highlightbackground="#27324f", bd=0, relief="flat")
        card.pack(fill="both", expand=True)

        header = tk.Frame(card, bg="#151b2d", height=48)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Frame(header, bg="#8796ff", width=3).pack(side="left", fill="y", pady=12)
        tk.Label(header, text="CIPHERTEXT ANALYSIS",
                 bg="#151b2d", fg="#cbd2e4",
                 font=("Segoe UI", 9, "bold")).pack(side="left", padx=12)

        self.cipher_box = self._text_box(card, "Ciphertext (key unknown)", 3)

        row = tk.Frame(card, bg="#151b2d")
        row.pack(fill="x", padx=14, pady=(0, 10))
        ttk.Button(row, text="Run cryptanalysis", style="Primary.TButton",
                   command=self.run_attack).pack(side="left")
        self.guess_var = tk.StringVar()
        tk.Label(row, textvariable=self.guess_var,
                 bg="#252f54", fg="#bdc5ff", bd=0, relief="flat",
                 font=("Segoe UI", 9, "bold"),
                 padx=12, pady=7).pack(side="left", padx=12)

        table = tk.Frame(card, bg="#283250", padx=1, pady=1)
        table.pack(fill="both", expand=True, padx=14, pady=(0, 14))
        self.tree = ttk.Treeview(table, columns=("key", "score", "text"),
                                 show="headings")
        for col, title, width in [
            ("key", "Key", 50),
            ("score", "Chi-squared", 100),
            ("text", "Candidate plaintext", 700),
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width, stretch=(col == "text"))
        self.tree.tag_configure("best", background="#3d4778", foreground="#f5f6ff")

        bar = ttk.Scrollbar(table, command=self.tree.yview)
        self.tree.configure(yscrollcommand=bar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        bar.pack(side="right", fill="y")

    def _build_freq_tab(self):
        frame = ttk.Frame(self.tabs, style="TFrame")
        self.tabs.add(frame, text="Letter Frequency")
        shell = tk.Frame(frame, bg="#101627")
        shell.pack(fill="both", expand=True, padx=4, pady=4)
        card = tk.Frame(shell, bg="#151b2d", highlightthickness=1,
                        highlightbackground="#27324f", bd=0, relief="flat")
        card.pack(fill="both", expand=True)

        tk.Label(card, text="FREQUENCY PROFILE",
                 bg="#151b2d", fg="#919bb3",
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=16, pady=(14, 2))
        tk.Label(card, text="CIPHERTEXT",
                 bg="#151b2d", fg="#9da9ff",
                 font=("Segoe UI", 8, "bold")).place(x=16, y=40)
        tk.Label(card, text="STANDARD ENGLISH",
                 bg="#151b2d", fg="#8995ad",
                 font=("Segoe UI", 8, "bold")).place(x=122, y=40)
        self.canvas = tk.Canvas(card, bg="#151b2d", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=16, pady=(24, 16))
        self.canvas.bind("<Configure>", lambda event: self.draw_chart())
        self.frequencies = None

    @staticmethod
    def read(box):
        return box.get("1.0", "end-1c")

    @staticmethod
    def write(box, text):
        box.delete("1.0", "end")
        box.insert("1.0", text)

    def show_error(self, message):
        self.status.set("Error: " + message)
        messagebox.showerror("Invalid input", message)

    def run_cipher(self, mode):
        try:
            text = caesar.validate_text(self.read(self.input_box))
            key = caesar.validate_key(self.key_var.get())
        except ValueError as error:
            self.write(self.output_box, "")
            self.write(self.steps_box, "")
            self.show_error(str(error))
            return
        function = caesar.encrypt if mode == "encrypt" else caesar.decrypt
        self.write(self.output_box, function(text, key))
        self.write(self.steps_box, "\n".join(caesar.steps(text, key, mode)))
        self.status.set(f"{mode.title()}ion done with key {key}.")

    def run_attack(self):
        self.tree.delete(*self.tree.get_children())
        self.guess_var.set("")
        try:
            text = caesar.validate_text(self.read(self.cipher_box))
        except ValueError as error:
            self.frequencies = None
            self.draw_chart()
            self.show_error(str(error))
            return

        results = caesar.all_shifts(text)
        best_key = min(results, key=lambda row: row[2])[0]
        for key, candidate, score in results:
            self.tree.insert(
                "", "end", iid=str(key),
                tags=("best",) if key == best_key else (),
                values=(key, f"{score:.1f}", candidate.replace("\n", " "))
            )
        self.tree.see(str(best_key))
        self.guess_var.set(f"Most likely key: {best_key} (highlighted)")
        self.frequencies = caesar.letter_frequencies(text)
        self.draw_chart()

        short = sum(caesar.letter_counts(text)) < 20
        self.status.set(
            "Short text: the guess may be wrong, check all rows."
            if short else
            "All 26 shifts shown. Read the highlighted row to confirm."
        )

    def draw_chart(self):
        canvas = self.canvas
        canvas.delete("all")
        width, height = canvas.winfo_width(), canvas.winfo_height()
        if self.frequencies is None:
            canvas.create_text(width / 2, height / 2,
                               text="Run cryptanalysis to generate the frequency profile",
                               fill="#8995ad", font=("Segoe UI", 10, "bold"))
            return

        canvas.configure(bg="#151b2d")
        left, right, bottom, top = 44, width - 18, height - 38, 24
        peak = max(max(self.frequencies), max(caesar.ENGLISH_FREQ))
        peak = max(peak, 5)
        scale = (bottom - top) / peak
        slot = (right - left) / 26
        for i in range(0, int(peak) + 1, 5):
            y = bottom - i * scale
            canvas.create_line(left, y, right, y, fill="#293250", width=1)
            canvas.create_text(left - 8, y, text=f"{i}", anchor="e",
                               fill="#7e89a5", font=("Segoe UI", 8))
        canvas.create_text(left - 8, top - 8, text="%", anchor="e",
                           fill="#7e89a5", font=("Segoe UI", 8, "bold"))
        for i, letter in enumerate(caesar.ALPHABET):
            x = left + i * slot
            bar_left = x + slot * .08
            bar_right = x + slot * .46
            user_top = bottom - self.frequencies[i] * scale
            eng_left = x + slot * .50
            eng_right = x + slot * .88
            eng_top = bottom - caesar.ENGLISH_FREQ[i] * scale

            canvas.create_rectangle(bar_left + 2, bottom - 1,
                                    bar_right + 2, bottom + 3,
                                    fill="#090d18", outline="", width=0)
            canvas.create_rectangle(bar_left, user_top,
                                    bar_right, bottom,
                                    fill="#8796ff", outline="", width=0)

            canvas.create_rectangle(eng_left, eng_top,
                                    eng_right, bottom,
                                    fill="#66718a", outline="", width=0)

            canvas.create_text(x + slot / 2, bottom + 14, text=letter,
                               fill="#919bb3", font=("Segoe UI", 8, "bold"))

    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if not path:
            return
        try:
            with open(path, encoding="utf-8") as handle:
                self.write(self.input_box, handle.read())
            self.status.set("File loaded.")
        except (OSError, UnicodeDecodeError):
            self.show_error("Could not read the file. Choose a UTF-8 text file.")

    def save_output(self):
        output = self.read(self.output_box)
        if not output:
            self.show_error("There is no output to save yet.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(output)
            self.status.set("Output saved.")
        except OSError:
            self.show_error("Could not save the file.")

    def send_to_attack(self):
        output = self.read(self.output_box)
        if not output:
            self.show_error("There is no output to send yet.")
            return
        self.write(self.cipher_box, output)
        self.tabs.select(1)

    def clear(self):
        for box in (self.input_box, self.output_box, self.steps_box):
            self.write(box, "")
        self.status.set("Cleared.")


if __name__ == "__main__":
    App().mainloop()
