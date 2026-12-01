import time
import tkinter as tk


class RAMClipboard:
    def __init__(self, root):
        self.root = root
        self.memory = ""
        self.last_activity = time.time()
        self.timeout = 60
        self.closed = False

        root.title("RAM Clipboard - Secure")
        root.geometry("650x470")
        root.configure(bg="#151922")
        root.resizable(False, False)

        tk.Label(
            root,
            text="RAM CLIPBOARD",
            font=("Segoe UI", 25, "bold"),
            fg="#00e6a0",
            bg="#151922",
        ).pack(pady=(20, 5))

        tk.Label(
            root,
            text="PRIVATE TEMPORARY MEMORY",
            font=("Segoe UI", 9),
            fg="#778399",
            bg="#151922",
        ).pack()

        self.editor = tk.Text(
            root,
            height=12,
            width=68,
            bg="#222a38",
            fg="white",
            insertbackground="white",
            font=("Consolas", 11),
            relief="flat",
            padx=12,
            pady=12,
            wrap="word",
        )
        self.editor.pack(padx=20, pady=20)

        buttons = tk.Frame(root, bg="#151922")
        buttons.pack()

        self.button(buttons, "ULOŽIT", self.save, "#087f65", 0)
        self.button(buttons, "VLOŽIT", self.paste, "#315b91", 1)
        self.button(buttons, "VYMAZAT", self.clear, "#a83245", 2)

        self.status = tk.Label(
            root,
            text="● RAM je prázdná",
            fg="#00e6a0",
            bg="#151922",
            font=("Segoe UI", 10),
        )
        self.status.pack(pady=12)

        self.timer_label = tk.Label(
            root,
            text="Automatické vymazání: 60 sekund nečinnosti",
            fg="#778399",
            bg="#151922",
        )
        self.timer_label.pack()

        root.protocol("WM_DELETE_WINDOW", self.close)

        self.editor.bind("<Control-c>", lambda event: "break")
        self.editor.bind("<Control-v>", lambda event: "break")
        self.editor.bind("<Control-x>", lambda event: "break")
        self.editor.bind("<KeyPress>", self.record_activity)
        self.editor.bind("<ButtonPress>", self.record_activity)

        self.check_timeout()

    def record_activity(self, _event=None):
        self.last_activity = time.time()

    def button(self, parent, text, command, color, col):
        tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            width=16,
            height=2,
            cursor="hand2",
        ).grid(row=0, column=col, padx=7)

    def save(self):
        self.memory = self.editor.get("1.0", "end-1c")
        self.last_activity = time.time()
        self.status.config(text="● Data bezpečně uložena v RAM")

    def paste(self):
        if self.memory:
            self.editor.delete("1.0", "end")
            self.editor.insert("1.0", self.memory)
            self.last_activity = time.time()
            self.status.config(text="● Obsah načten z RAM")
        else:
            self.status.config(text="● RAM je prázdná")

    def clear(self):
        self.memory = ""
        self.editor.delete("1.0", "end")
        self.last_activity = time.time()
        self.status.config(text="● RAM byla vymazána")

    def check_timeout(self):
        if self.closed:
            return

        remaining = self.timeout - (time.time() - self.last_activity)

        if remaining <= 0 and (
            self.memory or self.editor.get("1.0", "end-1c")
        ):
            self.clear()
            self.status.config(text="● Automatické vymazání provedeno")

        self.root.after(1000, self.check_timeout)

    def close(self):
        self.closed = True
        self.memory = ""
        self.editor.delete("1.0", "end")
        self.root.destroy()


def main():
    root = tk.Tk()
    RAMClipboard(root)
    root.mainloop()


if __name__ == "__main__":
    main()
