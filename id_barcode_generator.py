import qrcode
import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk

qr_image = None

DEVELOPER_INFO = "Developed by: মোঃ আবু বকর ছিদ্দিক | Mobile: 01646236310"

def generate_barcode():
    global qr_image

    id_no = entry_id.get()
    name = entry_name.get()
    designation = entry_designation.get()
    mobile = entry_mobile.get()

    company_name = entry_company.get()
    company_address = text_address.get("1.0", "end").strip()

    if id_no == "" or name == "" or designation == "" or mobile == "" or company_name == "":
        messagebox.showerror("Error", "সব প্রয়োজনীয় তথ্য দিন")
        return

    data = f"""
{company_name}
{company_address}

ID Card No: {id_no}
Name: {name}
Designation: {designation}
Mobile: {mobile}

{DEVELOPER_INFO}
"""

    qr_image = qrcode.make(data)

    img = qr_image.resize((250, 250))
    img = ImageTk.PhotoImage(img)

    label_img.config(image=img)
    label_img.image = img

    messagebox.showinfo("Success", "Barcode তৈরি হয়েছে। Save বাটনে ক্লিক করে ডাউনলোড করুন।")

def save_barcode():
    if qr_image is None:
        messagebox.showerror("Error", "আগে Barcode তৈরি করুন")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")],
        title="Save Barcode"
    )

    if file_path:
        qr_image.save(file_path)
        messagebox.showinfo("Saved", "Barcode সফলভাবে সেভ হয়েছে")

# GUI
root = tk.Tk()
root.title("ID Card Barcode Generator")
root.geometry("550x750")

tk.Label(root, text="ID Card Barcode Generator", font=("Arial", 16, "bold")).pack(pady=5)
tk.Label(root, text=DEVELOPER_INFO, fg="blue").pack(pady=3)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Company Name").grid(row=0, column=0, sticky="w")
entry_company = tk.Entry(frame, width=40)
entry_company.insert(0, "RootTOp Limited")
entry_company.grid(row=0, column=1, pady=3)

tk.Label(frame, text="Company Address").grid(row=1, column=0, sticky="nw")
text_address = tk.Text(frame, width=30, height=4)
text_address.insert("1.0", "House- 263 (2nd Floor), Road-19, Mohakhali DOHS,\nDhaka Cantonment, Dhaka-1206, Bangladesh\nContact: +8801746644478\nEmail: roottoplimited@gmail.com\nWebsite: www.roottopltd.com")
text_address.grid(row=1, column=1, pady=3)

tk.Label(frame, text="ID Card No").grid(row=2, column=0, sticky="w")
entry_id = tk.Entry(frame, width=40)
entry_id.grid(row=2, column=1, pady=3)

tk.Label(frame, text="Name").grid(row=3, column=0, sticky="w")
entry_name = tk.Entry(frame, width=40)
entry_name.grid(row=3, column=1, pady=3)

tk.Label(frame, text="Designation").grid(row=4, column=0, sticky="w")
entry_designation = tk.Entry(frame, width=40)
entry_designation.grid(row=4, column=1, pady=3)

tk.Label(frame, text="Mobile No").grid(row=5, column=0, sticky="w")
entry_mobile = tk.Entry(frame, width=40)
entry_mobile.grid(row=5, column=1, pady=3)

tk.Button(root, text="Generate Barcode", command=generate_barcode, bg="green", fg="white").pack(pady=10)
tk.Button(root, text="Save / Download Barcode", command=save_barcode, bg="blue", fg="white").pack(pady=5)

label_img = tk.Label(root)
label_img.pack(pady=10)

root.mainloop()
