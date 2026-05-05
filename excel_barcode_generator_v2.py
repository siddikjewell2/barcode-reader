import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
import pandas as pd
import qrcode
from PIL import Image, ImageTk
import io, os
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage

DEVELOPER_INFO = "Developed by: মোঃ আবু বকর ছিদ্দিক | Mobile: 01646236310"

class SecondColumnFolderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Second Column Folder QR Generator")
        self.df = None
        self.qr_images = {}
        self.folder_column_index = 1  # দ্বিতীয় কলাম

        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Load Excel/CSV", command=self.load_file).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Generate Barcodes for selected range", command=self.generate_barcodes).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Preview Barcode by Row", command=self.preview_barcode).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Export Excel with Barcode Images", command=self.export_excel).grid(row=0, column=3, padx=5)

        # Table
        table_frame = tk.Frame(root)
        table_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.tree = ttk.Treeview(table_frame)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Range input
        range_frame = tk.Frame(root)
        range_frame.pack(pady=5)
        tk.Label(range_frame, text="Start Row:").grid(row=0, column=0)
        self.start_entry = tk.Entry(range_frame, width=5)
        self.start_entry.grid(row=0, column=1, padx=5)
        tk.Label(range_frame, text="End Row:").grid(row=0, column=2)
        self.end_entry = tk.Entry(range_frame, width=5)
        self.end_entry.grid(row=0, column=3, padx=5)

        # QR Preview
        preview_frame = tk.Frame(root)
        preview_frame.pack(pady=10)
        tk.Label(preview_frame, text="Row Number for Preview:").grid(row=0, column=0)
        self.preview_entry = tk.Entry(preview_frame, width=5)
        self.preview_entry.grid(row=0, column=1, padx=5)
        self.preview_label = tk.Label(preview_frame)
        self.preview_label.grid(row=1, column=0, columnspan=2, pady=5)

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx;*.xls"), ("CSV files", "*.csv")])
        if not file_path:
            return
        try:
            if file_path.endswith('.csv'):
                self.df = pd.read_csv(file_path)
            else:
                self.df = pd.read_excel(file_path)

            self.df.columns = [str(col).strip() for col in self.df.columns]

            if len(self.df.columns) < 2:
                messagebox.showerror("Error", "File must have at least 2 columns.")
                self.df = None
                return

            self.show_table()
            messagebox.showinfo("Success", "File loaded successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file: {e}")

    def show_table(self):
        self.tree.delete(*self.tree.get_children())
        self.tree["columns"] = list(self.df.columns)
        self.tree["show"] = "headings"
        for col in self.df.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        for _, row in self.df.iterrows():
            self.tree.insert("", tk.END, values=list(row))

    def generate_barcodes(self):
        if self.df is None:
            messagebox.showerror("Error", "Load a file first!")
            return
        try:
            start = int(self.start_entry.get()) - 1
            end = int(self.end_entry.get())
        except:
            messagebox.showerror("Error", "Enter valid start and end row numbers.")
            return

        self.qr_images.clear()
        for idx in range(start, min(end, len(self.df))):
            row = self.df.iloc[idx]
            qr_data = ""
            for col in self.df.columns:
                qr_data += f"{col}: {row[col]}\n"
            qr_data += DEVELOPER_INFO

            qr = qrcode.QRCode(version=2, box_size=6, border=2)
            qr.add_data(qr_data)
            qr.make(fit=True)
            img = qr.make_image(fill='black', back_color='white')
            self.qr_images[idx] = img

            # Folder by second column value
            folder_name = str(row.iloc[self.folder_column_index]).strip()
            os.makedirs(folder_name, exist_ok=True)
            file_name = os.path.join(folder_name, f"row_{idx+1}.png")
            img.save(file_name)

        messagebox.showinfo("Success", f"QR Codes saved in folders by second column '{self.df.columns[self.folder_column_index]}'.")

    def preview_barcode(self):
        if not self.qr_images:
            messagebox.showerror("Error", "Generate QR Codes first!")
            return
        try:
            row_num = int(self.preview_entry.get()) - 1
        except:
            messagebox.showerror("Error", "Enter a valid row number.")
            return
        if row_num not in self.qr_images:
            messagebox.showerror("Error", "QR Code for this row not generated.")
            return
        img = self.qr_images[row_num]
        img_resized = img.resize((200, 200))
        self.tk_img = ImageTk.PhotoImage(img_resized)
        self.preview_label.config(image=self.tk_img)

    def export_excel(self):
        if self.df is None or not self.qr_images:
            messagebox.showerror("Error", "Generate QR Codes first!")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel files", "*.xlsx")])
        if not file_path:
            return

        wb = Workbook()
        ws = wb.active
        for col_idx, col in enumerate(self.df.columns, 1):
            ws.cell(row=1, column=col_idx, value=col)
        ws.cell(row=1, column=len(self.df.columns)+1, value="QR Code")

        for row_idx, (_, row) in enumerate(self.df.iterrows(), 2):
            for col_idx, value in enumerate(row, 1):
                ws.cell(row=row_idx, column=col_idx, value=value)
            if row_idx-2 in self.qr_images:
                img = self.qr_images[row_idx-2]
                bio = io.BytesIO()
                img.save(bio, format="PNG")
                bio.seek(0)
                xl_img = XLImage(bio)
                xl_img.width = 100
                xl_img.height = 100
                ws.add_image(xl_img, f"{chr(65+len(self.df.columns))}{row_idx}")

        wb.save(file_path)
        messagebox.showinfo("Success", f"Excel saved with QR Codes at:\n{file_path}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SecondColumnFolderApp(root)
    root.mainloop()
