import tkinter as tk
from tkinter import messagebox

def show_info(title: str, message: str):
    """Show info dialog."""
    messagebox.showinfo(title, message)

def show_error(title: str, message: str):
    """Show error dialog."""
    messagebox.showerror(title, message)

def center_window(window: tk.Tk, width: int = 800, height: int = 600):
    """Center the window on the screen."""
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    window.geometry(f"{width}x{height}+{x}+{y}")
