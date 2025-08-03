import qrcode

# Create a QRCode object with custom settings
qr = qrcode.QRCode(
    version=1,          # Controls size (1–40); 1 is smallest
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # Error correction level
    box_size=10,        # Size of each box in pixels
    border=5            # Border width (in boxes)
)

# Add your data
qr.add_data("https://www.youtube.com/watch?v=kj384l5D1zE&list=RDkj384l5D1zE&start_radio=1")
qr.make(fit=True)

# Customize colors
img = qr.make_image(fill_color="red", back_color="white")

# Save the image
img.save("ColoredQR.png")