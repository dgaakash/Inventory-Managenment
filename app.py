import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from config import *


class InventoryApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("950x600")
        self.root.resizable(False, False)

        self.build_ui()
    

    # User Interface
    def build_ui(self):
        frame = tk.Frame(self.root)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Form
        form = tk.LabelFrame(frame, text="Product Details")
        form.pack(fill="x")

        tk.Label(form, text="Product ID").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(form, text="Name").grid(row=0, column=2, padx=5, pady=5)
        tk.Label(form, text="Price").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(form, text="Quantity").grid(row=1, column=2, padx=5, pady=5)
        tk.Label(form, text="Low Stock Limit").grid(row=2, column=0, padx=5, pady=5)

        self.pid = tk.Entry(form)
        self.name = tk.Entry(form)
        self.price = tk.Entry(form)
        self.qty = tk.Entry(form)
        self.low_stock = tk.Entry(form)

        self.pid.grid(row=0, column=1)
        self.name.grid(row=0, column=3)
        self.price.grid(row=1, column=1)
        self.qty.grid(row=1, column=3)
        self.low_stock.grid(row=2, column=1)

        # Buttons
        btn_frame = tk.Frame(form)
        btn_frame.grid(row=3, columnspan=4, pady=10)

        tk.Button(btn_frame, text="Add", width=12).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Update", width=12).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Delete", width=12).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Export CSV", width=12).pack(side="left", padx=5)
        tk.Button(btn_frame, text="View Logs", width=12).pack(side="left", padx=5)

        # Search
        search_frame = tk.Frame(frame)
        search_frame.pack(fill="x", pady=10)

        tk.Label(search_frame, text="Search").pack(side="left")
        self.search_entry = tk.Entry(search_frame)
        self.search_entry.pack(side="left", padx=5)
        tk.Button(search_frame, text="Go").pack(side="left")

        # Table
        self.table = ttk.Treeview(
            frame,
            columns=("id", "name", "price", "qty", "low"),
            show="headings"
        )

        self.table.heading("id", text="Product ID")
        self.table.heading("name", text="Name")
        self.table.heading("price", text="Price")
        self.table.heading("qty", text="Quantity")
        self.table.heading("low", text="Low Stock Limit")

        self.table.column("id", width=120)
        self.table.column("name", width=220)
        self.table.column("price", width=100)
        self.table.column("qty", width=100)
        self.table.column("low", width=120)

        self.table.pack(fill="both", expand=True)

        self.table.tag_configure("low", background="tomato")

        self.table.bind("<ButtonRelease-1>")

if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryApp(root)
    root.mainloop()