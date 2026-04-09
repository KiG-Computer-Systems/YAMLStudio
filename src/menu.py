from tkinter import filedialog, messagebox
import tkinter as tk

def create_menu(root, editor):
    menubar = tk.Menu(root)

    filemenu = tk.Menu(menubar, tearoff=0)

    def open_file(event=None):
        try:
            filename = filedialog.askopenfilename(
                filetypes=[("YAML files", "*.yaml *.yml")]
            )
            if filename:
                with open(filename, "r", encoding="utf-8") as f:
                    editor.load_content(f.read(), filename)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open file:\n{e}")

    def save_file(event=None):
        try:
            filename = editor.current_file or filedialog.asksaveasfilename(
                defaultextension=".yaml",
                filetypes=[("YAML files", "*.yaml *.yml")]
            )
            if filename:
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(editor.get_content())
                editor.current_file = filename
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file:\n{e}")

    def close_file(event=None):
        editor.load_content("", None)

    filemenu.add_command(label="Open", accelerator="Ctrl+O", command=open_file)
    filemenu.add_command(label="Save", accelerator="Ctrl+S", command=save_file)
    filemenu.add_separator()
    filemenu.add_command(label="Close", accelerator="Ctrl+W", command=close_file)
    menubar.add_cascade(label="File", menu=filemenu)

    toolsmenu = tk.Menu(menubar, tearoff=0)
    toolsmenu.add_command(label="Validate YAML", accelerator="Ctrl+Shift+V", command=editor.validate)
    menubar.add_cascade(label="Tools", menu=toolsmenu)

    viewmenu = tk.Menu(menubar, tearoff=0)
    viewmenu.add_command(label="Toggle Theme", accelerator="Ctrl+T", command=editor.toggle_theme)
    viewmenu.add_command(label="Light Theme", command=lambda: editor.set_theme("light"))
    viewmenu.add_command(label="Dark Theme", command=lambda: editor.set_theme("dark"))
    menubar.add_cascade(label="View", menu=viewmenu)

    helpmenu = tk.Menu(menubar, tearoff=0)
    helpmenu.add_command(label="About", command=lambda: messagebox.showinfo("About", "YAML Studio\nPowered by Tkinter + PyYAML"))
    menubar.add_cascade(label="Help", menu=helpmenu)

    root.bind_all("<Control-o>", open_file)
    root.bind_all("<Control-s>", save_file)
    root.bind_all("<Control-w>", close_file)
    root.bind_all("<Control-Shift-V>", lambda e: editor.validate())
    root.bind_all("<Control-t>", lambda e: editor.toggle_theme())

    root.config(menu=menubar)
