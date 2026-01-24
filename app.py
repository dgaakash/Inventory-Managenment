import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from config import *


class InventoryApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("950x600")
        self.root.resizable(False, False)


if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryApp(root)
    root.mainloop()