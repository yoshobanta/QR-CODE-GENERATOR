import qrcode as qr
img = qr.make("https://www.youtube.com/watch?v=kj384l5D1zE&list=RDkj384l5D1zE&start_radio=1")
img.save("YourQR.png")


