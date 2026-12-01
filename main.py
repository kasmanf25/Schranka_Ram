import time
import tkinter as tk


class RAMClipboard:
    def __init__(self, root):
        self.root = root
        self.memory = ""
        self.last_activity = time.time()
        self.timeout = 60
        self.closed = False
        self.clipboard_text = None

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

        self.button(buttons, "KOPÍROVAT", self.save, "#087f65", 0)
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

        self.editor.bind("<Control-c>", self.copy_selection)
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
        if self.copy_to_clipboard(self.memory):
            self.status.config(text="● Text uložen v RAM a zkopírován do schránky")
        elif not self.memory:
            self.status.config(text="● Není co kopírovat")

    def copy_selection(self, _event=None):
        try:
            text = self.editor.get("sel.first", "sel.last")
        except tk.TclError:
            self.status.config(text="● Nejprve vyber text ke kopírování")
            return "break"

        if self.copy_to_clipboard(text):
            self.status.config(text="● Výběr zkopírován do schránky")
        return "break"

    def copy_to_clipboard(self, text):
        if not text:
            return False

        self.clipboard_text = None
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.root.update()
        except tk.TclError as error:
            self.status.config(text=f"● Kopírování selhalo: {error}")
            return False

        self.clipboard_text = text
        self.last_activity = time.time()
        return True

    def paste(self):
        if self.memory:
            self.editor.delete("1.0", "end")
            self.editor.insert("1.0", self.memory)
            self.last_activity = time.time()
            self.status.config(text="● Obsah načten z RAM")
        else:
            self.status.config(text="● RAM je prázdná")

    def clear_system_clipboard(self):
        if self.clipboard_text is None:
            return True

        try:
            current_text = self.root.clipboard_get()
        except tk.TclError:
            self.clipboard_text = None
            return True

        if current_text != self.clipboard_text:
            self.clipboard_text = None
            return True

        try:
            self.root.clipboard_clear()
            self.root.update()
        except tk.TclError as error:
            self.status.config(text=f"● Schránku se nepodařilo vymazat: {error}")
            return False

        self.clipboard_text = None
        return True

    def clear(self, success_message="● RAM byla vymazána"):
        clipboard_cleared = self.clear_system_clipboard()
        self.memory = ""
        self.editor.delete("1.0", "end")
        self.last_activity = time.time()
        if clipboard_cleared:
            self.status.config(text=success_message)

    def check_timeout(self):
        if self.closed:
            return

        remaining = self.timeout - (time.time() - self.last_activity)

        if remaining <= 0 and (
            self.memory
            or self.editor.get("1.0", "end-1c")
            or self.clipboard_text
        ):
            self.clear("● Automatické vymazání provedeno")

        self.root.after(1000, self.check_timeout)

    def close(self):
        self.closed = True
        self.clear("● RAM byla vymazána")
        self.root.destroy()


def main():
    root = tk.Tk()
    RAMClipboard(root)
    root.mainloop()


if __name__ == "__main__":
    main()
