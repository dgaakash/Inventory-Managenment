import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd

from database import InventoryDB
from config import APP_TITLE
from logger import logger


class InventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("950x600")
        self.root.resizable(False, False)

        self.db = InventoryDB()

        self.build_ui()
        self.load_data()

    # ---------------- UI ---------------- #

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

        tk.Button(btn_frame, text="Add", width=12, command=self.add_product).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Update", width=12, command=self.update_product).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Delete", width=12, command=self.delete_product).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Export CSV", width=12, command=self.export_csv).pack(side="left", padx=5)
        tk.Button(btn_frame, text="View Logs", width=12, command=self.show_logs).pack(side="left", padx=5)

        # Search
        search_frame = tk.Frame(frame)
        search_frame.pack(fill="x", pady=10)

        tk.Label(search_frame, text="Search").pack(side="left")
        self.search_entry = tk.Entry(search_frame)
        self.search_entry.pack(side="left", padx=5)
        tk.Button(search_frame, text="Go", command=self.search).pack(side="left")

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

        self.table.bind("<ButtonRelease-1>", self.select_row)

    # ---------------- Data ---------------- #

    def load_data(self):
        for i in self.table.get_children():
            self.table.delete(i)

        low_stock_items = []

        for item in self.db.get_all():
            # fallback for old records
            low_limit = item.get("low_stock", 5)   # default = 5 if missing
            quantity = item.get("quantity", 0)

            tag = ""
            if quantity <= low_limit:
                tag = "low"
                low_stock_items.append({
                    "name": item.get("name", ""),
                    "quantity": quantity
                })

            self.table.insert("", "end", values=(
                item.get("product_id", ""),
                item.get("name", ""),
                item.get("price", 0),
                quantity,
                low_limit
            ), tags=(tag,))

        if low_stock_items:
            self.show_low_stock_alert(low_stock_items)

    def show_logs(self):
        log_window = tk.Toplevel(self.root)
        log_window.title("Application Logs")
        log_window.geometry("800x500")
        log_window.resizable(False, False)

        text_area = tk.Text(log_window, wrap="none")
        text_area.pack(fill="both", expand=True)

        scrollbar_y = tk.Scrollbar(log_window, orient="vertical", command=text_area.yview)
        scrollbar_y.pack(side="right", fill="y")

        scrollbar_x = tk.Scrollbar(log_window, orient="horizontal", command=text_area.xview)
        scrollbar_x.pack(side="bottom", fill="x")

        text_area.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)

        try:
            with open("logs/app.log", "r") as file:
                content = file.read()
                text_area.insert("1.0", content)
        except FileNotFoundError:
            text_area.insert("1.0", "Log file not found.")

        text_area.config(state="disabled")

    # ---------------- CRUD ---------------- #

    def add_product(self):
        try:
            data = {
                "product_id": self.pid.get(),
                "name": self.name.get(),
                "price": float(self.price.get()),
                "quantity": int(self.qty.get()),
                "low_stock": int(self.low_stock.get() or 5)  # default 5
            }

            self.db.add_product(data)
            self.load_data()
            messagebox.showinfo("Success", "Product Added Successfully")

        except Exception as e:
            logger.error(str(e))
            messagebox.showerror("Error", "Invalid input data")


    def update_product(self):
        try:
            pid = self.pid.get()

            data = {
                "name": self.name.get(),
                "price": float(self.price.get()),
                "quantity": int(self.qty.get()),
                "low_stock": int(self.low_stock.get() or 5)
            }

            self.db.update_product(pid, data)
            self.load_data()
            messagebox.showinfo("Updated", "Product Updated Successfully")

        except Exception as e:
            logger.error(str(e))
            messagebox.showerror("Error", "Invalid input data")


    def delete_product(self):
        pid = self.pid.get()

        if not pid:
            messagebox.showerror("Error", "Select a product first")
            return

        self.db.delete_product(pid)
        self.load_data()
        messagebox.showwarning("Deleted", "Product Deleted Successfully")

    # ---------------- Extra ---------------- #

    def search(self):
        keyword = self.search_entry.get()

        for i in self.table.get_children():
            self.table.delete(i)

        for item in self.db.search(keyword):
            self.table.insert("", "end", values=(
                item["product_id"],
                item["name"],
                item["price"],
                item["quantity"],
                item["low_stock"]
            ))

    def export_csv(self):
        data = self.db.get_all()

        if not data:
            messagebox.showwarning("Empty", "No data to export")
            return

        df = pd.DataFrame(data)
        df.drop(columns=["_id"], inplace=True)

        file = filedialog.asksaveasfilename(defaultextension=".csv")
        if file:
            df.to_csv(file, index=False)
            logger.info("CSV Exported")
            messagebox.showinfo("Exported", "CSV File Saved Successfully")

    def select_row(self, event):
        selected = self.table.focus()
        values = self.table.item(selected, "values")

        if values:
            self.pid.delete(0, tk.END)
            self.name.delete(0, tk.END)
            self.price.delete(0, tk.END)
            self.qty.delete(0, tk.END)
            self.low_stock.delete(0, tk.END)

            self.pid.insert(0, values[0])
            self.name.insert(0, values[1])
            self.price.insert(0, values[2])
            self.qty.insert(0, values[3])
            self.low_stock.insert(0, values[4] or 5)


    # ---------------- Alert ---------------- #

    def show_low_stock_alert(self, items):
        msg = "LOW STOCK ALERT\n\n"

        for item in items:
            msg += f"{item['name']} — Remaining: {item['quantity']}\n"
            logger.warning(f"LOW STOCK: {item['name']} | Qty: {item['quantity']}")

        messagebox.showwarning("Low Stock Alert", msg)


if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryApp(root)
    root.mainloop()
