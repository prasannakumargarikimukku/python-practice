import pandas as pd
import qrcode
import zipfile
import os
from tkinter import Tk, filedialog, messagebox

# Hide root window
root = Tk()
root.withdraw()

# Ask user to select Excel file
excel_path = filedialog.askopenfilename(
    title="Select Excel file",
    filetypes=[("Excel files", "*.xlsx *.xls")]
)

if not excel_path:
    messagebox.showerror("Error", "No file selected")
    exit()

# Folder where QR will be saved
save_folder = r"C:\Users\prasa\OneDrive\Desktop\QRcode\QR_code"
os.makedirs(save_folder, exist_ok=True)

# Read Excel
try:
    df = pd.read_excel(excel_path)
except Exception as e:
    messagebox.showerror("Error", f"Excel read error:\n{e}")
    exit()

# Check required columns
if "Event name" not in df.columns or "Event Pass Code" not in df.columns:
    messagebox.showerror("Error", "Excel must contain:\nEvent name & Event Pass Code")
    exit()

qr_files = []

for _, row in df.iterrows():
    event_name = str(row["Event name"])
    password = str(row["Event Pass Code"])

    # Generate QR with ONLY password
    qr = qrcode.make(password)

    safe_name = event_name.replace("/", "-")
    file_path = os.path.join(save_folder, f"{safe_name}.png")

    qr.save(file_path)
    qr_files.append(file_path)

# Create ZIP file
zip_path = os.path.join(save_folder, "All_Event_QR_Codes.zip")

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
    for file in qr_files:
        zipf.write(file, arcname=os.path.basename(file))

# 🧹 remove originals
for file in qr_files:
    os.remove(file)

messagebox.showinfo("Success", f"QR Codes generated!\nZIP saved at:\n{zip_path}")

