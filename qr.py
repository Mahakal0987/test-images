import qrcode
from images import save_image

# ===== INPUT =====
data = input("Enter text or URL for QR Code: ")

# ===== CREATE QR =====
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=4
)

qr.add_data(data)
qr.make(fit=True)

# ===== GENERATE IMAGE =====
img = qr.make_image(fill_color="black", back_color="white")

# ===== SAVE IMAGE =====
filename = "qrcode.png"
save_image(img, filename)
#======================================
#      End
#======================================