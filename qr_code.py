import qrcode
image = qrcode.make('itz.mj_25')
image.save('mj_qrcode.png')
print("QR code generated and saved as 'mj_qrcode.png'.")