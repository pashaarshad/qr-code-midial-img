import qrcode
from PIL import Image

# Step 1: Create QR code instance
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

# Step 2: Add your web link here
url = "https://sdc-fest.vercel.app/events/logic-overload"   # ✅ Correct string assignment
qr.add_data(url)
qr.make(fit=True)

# Step 3: Generate QR code image
qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

# Step 4: Load logo image
logo = Image.open(r"mainlogo.webp")  # replace with your logo file path

# Step 5: Resize logo
qr_width, qr_height = qr_img.size
logo_size = qr_width // 4
logo = logo.resize((logo_size, logo_size), Image.LANCZOS)

# Step 6: Position logo at center
pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)

# Step 7: Paste logo
qr_img.paste(logo, pos, mask=logo if logo.mode == "RGBA" else None)

# Step 8: Save final QR code
qr_img.save("sdc-fest.png")

print("QR code with logo generated successfully!")