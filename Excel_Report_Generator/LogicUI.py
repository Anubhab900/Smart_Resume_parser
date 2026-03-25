import tkinter as tk
from tkinter import filedialog, ttk, messagebox
from Logic import take_csv,pivot_tables
from Excel_Styling import *


class DashboardApp:

    def __init__(self, root):
        self.root = root
        self.root.title("File Manager")
        self.root.geometry("1000x600")
        self.root.configure(bg="#2c3e50")

        self.data = None

        self.create_ui()

    def create_ui(self):
        # Sidebar
        sidebar = tk.Frame(self.root, bg="#34495e", width=200)
        sidebar.pack(side="left", fill="y")

        tk.Label(sidebar, text="Dashboard", bg="#34495e",
                 fg="white", font=("Arial", 16, "bold")).pack(pady=20)

        tk.Button(sidebar, text="Load CSV", command=self.load_csv).pack(fill="x", pady=5)
        tk.Button(sidebar, text="Show Data", command=self.show_data).pack(fill="x", pady=5)
        tk.Button(sidebar, text="Pivot Table", command=self.create_pivot).pack(fill="x", pady=5)
        tk.Button(sidebar, text="Export Excel", command=self.export_excel).pack(fill="x", pady=5)

        # Main area
        self.main_frame = tk.Frame(self.root, bg="#ecf0f1")
        self.main_frame.pack(side="right", expand=True, fill="both")

        self.tree = ttk.Treeview(self.main_frame)
        self.tree.pack(expand=True, fill="both")

    # ------------------ FUNCTIONS ------------------

    def load_csv(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if file_path:
            self.data = take_csv(file_path)
            messagebox.showinfo("Success", "CSV Loaded Successfully")

    def show_data(self):
        if self.data is None:
            return

        self.clear_tree()

        self.tree["columns"] = list(self.data.columns)
        self.tree["show"] = "headings"

        for col in self.data.columns:
            self.tree.heading(col, text=col)

        for _, row in self.data.iterrows():
            self.tree.insert("", "end", values=list(row))

    def create_pivot(self):
        if self.data is None:
            return

        try:
            pivot = pivot_tables(
                index_name=self.data.columns[0],
                pivot_index=self.data.columns[1],
                aggrefunc="sum"
            )

            self.clear_tree()

            self.tree["columns"] = list(pivot.columns)
            self.tree["show"] = "headings"

            for col in pivot.columns:
                self.tree.heading(col, text=col)

            for idx, row in pivot.iterrows():
                self.tree.insert("", "end", values=list(row))

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def export_excel(self):
        if self.data is None:
            return

        try:
            title("Dashboard Data")
            global data
            data = self.data.values.tolist()

            Write_Data()
            Header_Styling(True, "FFFFFF", "000000", "000000", "solid", "center")
            Border_Styling("thin", {"A": 20, "B": 20, "C": 20})

            Save_Excel_File("output")
            messagebox.showinfo("Success", "Excel Exported")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def clear_tree(self):
        for item in self.tree.get_children():
            self.tree.delete(item)


def main():
    root = tk.Tk()
    app = DashboardApp(root)
    root.mainloop()