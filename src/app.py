import tkinter as tk
from src.menu import create_menu
from src.editor import YAMLEditor
from src.utils import center_window

class YAMLStudio(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("YAML Studio")

        center_window(self, width=800, height=600)

        self.editor = YAMLEditor(self)
        self.editor.pack(fill="both", expand=True)

        # Menu
        create_menu(self, self.editor)

        # Горячие клавиши
        self.bind("<Control-o>", lambda e: self.editor.open_file())
        self.bind("<Control-s>", lambda e: self.editor.save_file())
        self.bind("<Control-w>", lambda e: self.editor.close_file())
        self.bind("<Control-Shift-V>", lambda e: self.editor.validate())
        self.bind("<Control-t>", lambda e: self.editor.toggle_theme())

def main():
    try:
        app = YAMLStudio()
        app.mainloop()
    except Exception as e:
        print(f"Application failed to start: {e}")

if __name__ == "__main__":
    main()
