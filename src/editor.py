import tkinter as tk
from tkinter import messagebox, filedialog
from src.validator import validate_yaml

class YAMLEditor(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.current_file = None
        self.theme = "light"

        self.line_numbers = tk.Text(self, width=4, padx=4, takefocus=0, border=0,
                                    background="#f0f0f0", state="disabled")
        self.line_numbers.pack(side="left", fill="y")

        self.text = tk.Text(self, wrap="none", font=("Consolas", 12))
        self.text.pack(side="right", fill="both", expand=True)

        self.text.tag_configure("key", foreground="blue")
        self.text.tag_configure("value", foreground="green")
        self.text.tag_configure("comment", foreground="gray")
        self.text.tag_configure("error", background="red", foreground="white")

        self.text.bind("<KeyRelease>", lambda e: (self.highlight(), self.update_line_numbers()))
        self.update_line_numbers()
        self.apply_theme()

    def open_file(self, event=None):
        filename = filedialog.askopenfilename(
            filetypes=[("YAML files", "*.yaml *.yml"), ("All files", "*.*")]
        )
        if filename:
            with open(filename, "r", encoding="utf-8") as f:
                self.load_content(f.read(), filename)

    def save_file(self, event=None):
        filename = self.current_file or filedialog.asksaveasfilename(
            defaultextension=".yaml",
            filetypes=[("YAML files", "*.yaml *.yml"), ("All files", "*.*")]
        )
        if filename:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(self.get_content())
            self.current_file = filename

    def close_file(self, event=None):
        self.load_content("", None)

    def load_content(self, content, filename=None):
        self.text.delete("1.0", tk.END)
        self.text.insert(tk.END, content)
        self.current_file = filename
        self.highlight()
        self.update_line_numbers()

    def get_content(self):
        return self.text.get("1.0", tk.END)

    def update_line_numbers(self):
        self.line_numbers.config(state="normal")
        self.line_numbers.delete("1.0", tk.END)
        line_count = int(self.text.index("end-1c").split(".")[0])
        for i in range(1, line_count + 1):
            self.line_numbers.insert(tk.END, f"{i}\n")
        self.line_numbers.config(state="disabled")

    def highlight(self):
        self.remove_highlight()
        content = self.get_content()
        for line_num, line in enumerate(content.splitlines(), start=1):
            if line.strip().startswith("#"):
                self.text.tag_add("comment", f"{line_num}.0", f"{line_num}.end")
            elif ":" in line:
                key, _, value = line.partition(":")
                self.text.tag_add("key", f"{line_num}.0", f"{line_num}.{len(key)}")
                if value.strip():
                    self.text.tag_add("value", f"{line_num}.{len(key)+1}", f"{line_num}.end")

    def remove_highlight(self):
        self.text.tag_remove("key", "1.0", tk.END)
        self.text.tag_remove("value", "1.0", tk.END)
        self.text.tag_remove("comment", "1.0", tk.END)
        self.text.tag_remove("error", "1.0", tk.END)

    def validate(self, event=None):
        content = self.get_content()
        valid, error = validate_yaml(content)
        if valid:
            messagebox.showinfo("Validation", "YAML is valid ✅")
            self.highlight()
        else:
            self.remove_highlight()
            messagebox.showerror("Validation", f"Invalid YAML:\n{error}")

            line_num, col_num = None, 0
            if hasattr(error, "problem_mark"):
                line_num = error.problem_mark.line + 1
                col_num = error.problem_mark.column
            else:
                import re
                match = re.search(r"line (\d+)", str(error))
                if match:
                    line_num = int(match.group(1))

            if line_num:
                try:
                    self.text.tag_add("error", f"{line_num}.{col_num}", f"{line_num}.{col_num+1}")
                except Exception:
                    self.text.tag_add("error", f"{line_num}.0", f"{line_num}.end")
            else:
                self.text.tag_add("error", "1.0", "end")

    def set_theme(self, theme: str):
        if theme not in ("light", "dark"):
            return
        self.theme = theme
        self.apply_theme()

    def toggle_theme(self, event=None):
        self.theme = "dark" if self.theme == "light" else "light"
        self.apply_theme()

    def apply_theme(self):
        if self.theme == "light":
            self.text.config(bg="white", fg="black", insertbackground="black")
            self.line_numbers.config(bg="#f0f0f0", fg="black")
        else:
            self.text.config(bg="#1e1e1e", fg="white", insertbackground="white")
            self.line_numbers.config(bg="#2e2e2e", fg="white")