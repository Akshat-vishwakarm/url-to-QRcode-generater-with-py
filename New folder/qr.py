import qrcode

url = input("Enter URL for QR code: ").strip()

store = r"C:\Users\Akshat\Downloads\New folder\stttore\qrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save(store)

print("QR Code saved successfully!")