import pandas as pd
import qrcode
import os

COMPANY_DEVELOPER = "Developed by: মোঃ আবু বকর ছিদ্দিক | 01646236310"

input_excel = "input.xlsx"
output_excel = "output_with_barcode.xlsx"

barcode_folder = "barcodes"
os.makedirs(barcode_folder, exist_ok=True)

df = pd.read_excel(input_excel)

barcode_paths = []

for index, row in df.iterrows():
    data = f"""
Company: {row['Company name']}
ID No: {row['Id No']}
Name: {row['Name']}
Appointment: {row['Appointment']}
Blood Group: {row['Blood Group']}
Contact: {row['Contact']}

{COMPANY_DEVELOPER}
"""

    qr = qrcode.make(data)
    barcode_file = f"{barcode_folder}/{row['Id No']}.png"
    qr.save(barcode_file)

    barcode_paths.append(barcode_file)

df["barcode"] = barcode_paths

df.to_excel(output_excel, index=False)

print("সব Barcode তৈরি হয়েছে")
print("Output File:", output_excel)
