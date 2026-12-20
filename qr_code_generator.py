import qrcode
data = input("Enter the data to encode in the QR code: ").strip()
filename = input("Enter the filename to save the QR code: ").strip()
if not filename.lower().endswith(".png"):
    filename += ".png"
qr = qrcode.QRCode(box_size=10, border=5)
qr.add_data(data)
qr.make(fit=True)
image = qr.make_image(fill_color="black", back_color="white")
image.save(filename)
print(f"QR code saved as {filename}")