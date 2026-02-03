import qrcode
import webbrowser
import tkinter as tk
from tkinter import messagebox

def generate_qr_codes(phone_number):
    # Generate QR code for phone dialing
    qr_phone = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr_phone.add_data(f'tel:{phone_number}')
    qr_phone.make(fit=True)

    # Generate QR code for WhatsApp chatting
    qr_whatsapp = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr_whatsapp.add_data(f'https://wa.me/{phone_number}')
    qr_whatsapp.make(fit=True)

    # Create images from the QR Code instances
    img_phone = qr_phone.make_image(fill_color="black", back_color="white")
    img_whatsapp = qr_whatsapp.make_image(fill_color="black", back_color="white")

    # Save the images
    img_phone.save('phone_qr_code.png')
    img_whatsapp.save('whatsapp_qr_code.png')

    messagebox.showinfo("QR Codes Generated", "QR Codes generated successfully.")

def generate_qr():
    phone_number = entry_phone_number.get()
    if phone_number:
        generate_qr_codes(phone_number)
        entry_phone_number.delete(0, tk.END)  # Clear the text field
        webbrowser.open('phone_qr_code.png')
        webbrowser.open('whatsapp_qr_code.png')
    else:
        messagebox.showerror("Error", "Please enter a valid mobile number.")

# Create GUI
root = tk.Tk()
root.title("QR Code Generator")
root.geometry("300x150")

label_phone = tk.Label(root, text="Enter your mobile number (include country code):")
label_phone.pack(pady=5)

entry_phone_number = tk.Entry(root)
entry_phone_number.pack(pady=5)

button_generate = tk.Button(root, text="Generate QR Codes", command=generate_qr)
button_generate.pack(pady=5)

root.mainloop()